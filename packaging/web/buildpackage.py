#!/usr/bin/env python3

import json
import os
import shutil
import sys
import urllib.error
import urllib.request
from pathlib import Path


DEFAULT_BASE_URL = "https://playground-gateway-v2-snduoq54tq-uc.a.run.app/api/server/b19517d4-14e6-4e0a-856c-3b85cc694aa4"


def log(message):
	print(message, flush=True)


def fetch_bytes(base_url, path):
	url = base_url.rstrip("/") + "/" + path.lstrip("/")
	try:
		with urllib.request.urlopen(url, timeout=120) as response:
			return response.read()
	except urllib.error.HTTPError as e:
		raise RuntimeError(f"Failed to fetch {url}: HTTP {e.code}") from e


def fetch_text(base_url, path):
	return fetch_bytes(base_url, path).decode("utf-8")


def fetch_first(base_url, paths):
	last_error = None
	for path in paths:
		try:
			return fetch_bytes(base_url, path)
		except RuntimeError as e:
			last_error = e

	raise last_error


def write_bytes(path, data):
	path.parent.mkdir(parents=True, exist_ok=True)
	path.write_bytes(data)


def write_text(path, data):
	write_bytes(path, data.encode("utf-8"))


def copy_tree(src, dst):
	if dst.exists():
		shutil.rmtree(dst)
	shutil.copytree(src, dst)


def remove_yaml_block(text, key):
	lines = text.splitlines()
	out = []
	i = 0
	while i < len(lines):
		line = lines[i]
		if line.startswith("\t" + key):
			i += 1
			while i < len(lines):
				next_line = lines[i]
				if next_line.startswith("\t\t") or next_line == "":
					i += 1
					continue
				break
			continue

		out.append(line)
		i += 1

	return "\n".join(out) + "\n"


def remove_player_trait_block(text, key):
	lines = text.splitlines()
	out = []
	i = 0
	while i < len(lines):
		line = lines[i]
		if line.startswith("\t" + key):
			i += 1
			while i < len(lines):
				next_line = lines[i]
				if next_line.startswith("\t\t") or next_line == "":
					i += 1
					continue
				break
			continue

		out.append(line)
		i += 1

	return "\n".join(out) + "\n"


def transform_hardtakeoff_for_web(mod_dir):
	"""Keep the browser build loadable without the desktop-only custom DLL.

	The public OpenRA.Web runtime already contains OpenRA.Game/Common/Cnc, but
	does not include this SDK's OpenRA.Mods.Example assembly. Until that runtime
	is built from source with our assembly in its boot manifest, the web bundle
	uses the presentation/reskin layer and disables the custom AGI notification
	and prerequisite traits that would otherwise fail manifest loading.
	"""

	mod_yaml = mod_dir / "mod.yaml"
	text = mod_yaml.read_text()
	text = text.replace(
		"Assemblies: OpenRA.Mods.Common.dll, OpenRA.Mods.Cnc.dll, OpenRA.Mods.Example.dll",
		"Assemblies: OpenRA.Mods.Common.dll, OpenRA.Mods.Cnc.dll")
	text = text.replace("LoadScreen: HardTakeoffLoadScreen", "LoadScreen: LogoStripeLoadScreen")
	if "\tText:" not in text[text.find("LoadScreen: LogoStripeLoadScreen"):text.find("ServerTraits:")]:
		text = text.replace(
			"\tImage3x: hardtakeoff|bits/ui/loadscreen-3x.png\n",
			"\tImage3x: hardtakeoff|bits/ui/loadscreen-3x.png\n\tText: Loading Hard Takeoff..., Training AGI..., Counting Data Centers...\n")
	mod_yaml.write_text(text)

	world = mod_dir / "rules" / "world.yaml"
	text = world.read_text()
	for key in (
		"GrantPrerequisiteOnActorCount@DATACENTER_GATE:",
		"GrantPrerequisiteOnActorCount@DATACENTER_MID:",
		"GrantPrerequisiteOnPositivePower@AGI_POWER:",
		"PlaysGlobalSpeechOnProductionStarted@AGI_TRAINING:",
	):
		text = remove_player_trait_block(text, key)
	world.write_text(text)

	structures = mod_dir / "rules" / "structures.yaml"
	text = structures.read_text()
	text = text.replace("Prerequisites: datacenter-count, ~techlevel.high", "Prerequisites: techcenter, ~techlevel.high")
	text = remove_yaml_block(text, "PlaysGlobalSpeechOnAddedToWorld:")
	structures.write_text(text)

	infantry = mod_dir / "rules" / "infantry.yaml"
	text = infantry.read_text()
	text = text.replace("Prerequisites: ~tent, datacenter-count-mid, ~techlevel.high", "Prerequisites: ~tent, techcenter, ~techlevel.high")
	text = text.replace("Prerequisites: ~barr, datacenter-count-mid, ~techlevel.medium", "Prerequisites: ~barr, techcenter, ~techlevel.medium")
	text = text.replace("Prerequisites: ~barracks, rsi, datacenter-count, commando-alive, agi-power-positive", "Prerequisites: ~barracks, rsi, commando-alive")
	text = remove_yaml_block(text, "PlaysGlobalSpeechOnAddedToWorld:")
	infantry.write_text(text)

	intro = mod_dir / "bits" / "ui" / "hard-takeoff.mp4"
	if intro.exists():
		intro.unlink()

	source_ui = mod_dir / "source-ui"
	if source_ui.exists():
		shutil.rmtree(source_ui)


def iter_files(root):
	for path in sorted(root.rglob("*")):
		if path.is_file():
			yield path


def append_mod_entries(bundle_path, entries, root, prefix):
	with bundle_path.open("ab") as bundle:
		for path in iter_files(root):
			rel = path.relative_to(root).as_posix()
			data = path.read_bytes()
			offset = bundle.tell()
			bundle.write(data)
			entries.append({
				"path": f"{prefix}/{rel}",
				"offset": offset,
				"length": len(data),
			})


def mirror_openra_web_runtime(sdk_root, output_dir, base_url, mod_id):
	log(f"Mirroring OpenRA.Web runtime from {base_url}")
	if output_dir.exists():
		shutil.rmtree(output_dir)
	output_dir.mkdir(parents=True)

	# Host files and static engine data.
	for path in (
		"index.html",
		"VERSION",
		"asset-bundles.json",
		"assets/content-bundle.bin",
		"assets/mods-bundle.bin",
	):
		log(f"Fetching {path}")
		write_bytes(output_dir / path, fetch_bytes(base_url, path))

	for path in (
		"js/webgl-interop.js",
		"js/input-interop.js",
		"js/font-interop.js",
		"js/audio-interop.js",
		"js/game-loop.js",
		"js/persistent-fs.js",
	):
		log(f"Fetching {path}")
		write_bytes(output_dir / path, fetch_bytes(base_url, path))

	glsl_index = [
		"combined.vert",
		"combined.frag",
		"model.vert",
		"model.frag",
		"postprocess.vert",
		"postprocess_flash.frag",
		"postprocess_tint.frag",
		"postprocess_chronoshift.frag",
		"postprocess_menufade.frag",
		"postprocess_textured.vert",
		"postprocess_textured_sonic.frag",
		"postprocess_textured_vortex.frag",
	]
	for shader in glsl_index:
		path = f"glsl/{shader}"
		log(f"Fetching {path}")
		write_bytes(output_dir / path, fetch_bytes(base_url, path))

	boot = json.loads(fetch_text(base_url, "_framework/blazor.boot.json"))
	framework_names = {"blazor.webassembly.js", "dotnet.js", "blazor.boot.json"}
	for group in ("jsModuleNative", "jsModuleRuntime", "wasmNative", "icu", "assembly", "pdb"):
		framework_names.update(boot.get("resources", {}).get(group, {}).keys())

	for name in sorted(framework_names):
		path = f"_framework/{name}"
		log(f"Fetching {path}")
		data = fetch_first(base_url, (path, f"assets/_framework/{name}"))
		write_bytes(output_dir / path, data)
		write_bytes(output_dir / "assets" / "_framework" / name, data)

	# Overlay Hard Takeoff into the existing RA/common mods bundle.
	tmp_mod_root = output_dir / ".tmp-hardtakeoff"
	copy_tree(sdk_root / "mods" / mod_id, tmp_mod_root / mod_id)
	transform_hardtakeoff_for_web(tmp_mod_root / mod_id)

	bundle_index = json.loads((output_dir / "asset-bundles.json").read_text())
	mods_bundle = next(bundle for bundle in bundle_index["bundles"] if bundle["name"] == "mods")
	mods_bundle_path = output_dir / mods_bundle["data"]
	append_mod_entries(mods_bundle_path, mods_bundle["entries"], tmp_mod_root / mod_id, mod_id)
	mods_bundle["count"] = len(mods_bundle["entries"])
	mods_bundle["bytes"] = mods_bundle_path.stat().st_size
	write_text(output_dir / "asset-bundles.json", json.dumps(bundle_index, indent=2) + "\n")
	shutil.rmtree(tmp_mod_root)

	boot_config = {
		"documentTitle": "Hard Takeoff - Browser",
		"loadingTitle": "Loading Hard Takeoff...",
		"modId": mod_id,
		"requiredPaths": [
			"/openra/VERSION",
			"/openra/glsl/combined.vert",
			"/openra/mods/ra/mod.yaml",
			"/openra/mods/ra.oramod",
			"/openra/mods/common.oramod",
			f"/openra/mods/{mod_id}/mod.yaml",
			"/openra-support/settings.yaml",
			"/openra-support/Content/ra/v2/local.mix",
		],
		"supportDirectories": [
			"/openra-support/Content/ra/v2/expand",
			"/openra-support/Content/ra/v2/cnc",
		],
		"defaultSkirmishTitle": "Desert Rats",
	}
	write_text(output_dir / "boot-config.json", json.dumps(boot_config, indent=2) + "\n")

	log(f"Web bundle written to {output_dir}")


def main():
	sdk_root = Path(os.environ.get("SDK_ROOT", Path(__file__).resolve().parents[2])).resolve()
	output_dir = Path(os.environ.get("WEB_OUTPUT_DIRECTORY", sdk_root / "build" / "web")).resolve()
	mod_id = os.environ.get("MOD_ID", "hardtakeoff")
	base_url = os.environ.get("WEB_OPENRA_WEB_BASE_URL", DEFAULT_BASE_URL)
	mirror_openra_web_runtime(sdk_root, output_dir, base_url, mod_id)


if __name__ == "__main__":
	try:
		main()
	except Exception as e:
		print(f"error: {e}", file=sys.stderr)
		sys.exit(1)
