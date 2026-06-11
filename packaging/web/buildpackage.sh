#!/bin/sh

set -e

if command -v python3 >/dev/null 2>&1; then
	PYTHON="python3"
else
	command -v python >/dev/null 2>&1 || { echo >&2 "The web build requires python."; exit 1; }
	PYTHON="python"
fi

require_variables() {
	missing=""
	for i in "$@"; do
		eval check="\$$i"
		[ -z "${check}" ] && missing="${missing}   ${i}\n"
	done
	if [ ! -z "${missing}" ]; then
		echo "Required mod.config variables are missing:\n${missing}Repair your mod.config (or user.config) and try again."
		exit 1
	fi
}

SCRIPT=$(${PYTHON} -c "import os; print(os.path.realpath('$0'))")
SCRIPT_DIR=$(dirname "${SCRIPT}")
TEMPLATE_ROOT=$(${PYTHON} -c "import os; print(os.path.realpath('${SCRIPT_DIR}/../..'))")

# shellcheck source=../../mod.config
. "${TEMPLATE_ROOT}/mod.config"

if [ -f "${TEMPLATE_ROOT}/user.config" ]; then
	# shellcheck source=../../user.config
	. "${TEMPLATE_ROOT}/user.config"
fi

WEB_ENGINE_DIRECTORY="${WEB_ENGINE_DIRECTORY:-./engine-web}"
WEB_TARGETPLATFORM="${WEB_TARGETPLATFORM:-browser-wasm}"
WEB_OUTPUT_DIRECTORY="${WEB_OUTPUT_DIRECTORY:-./build/web}"
WEB_RUNTIME_SOURCE="${WEB_RUNTIME_SOURCE:-rosebud-openra}"

require_variables "MOD_ID" "WEB_ENGINE_DIRECTORY" "WEB_TARGETPLATFORM" "WEB_OUTPUT_DIRECTORY"

if [ "${WEB_RUNTIME_SOURCE}" != "custom-engine" ]; then
	SDK_ROOT="${TEMPLATE_ROOT}" \
	MOD_ID="${MOD_ID}" \
	WEB_OUTPUT_DIRECTORY="${WEB_OUTPUT_DIRECTORY}" \
	WEB_OPENRA_WEB_BASE_URL="${WEB_OPENRA_WEB_BASE_URL:-}" \
		"${PYTHON}" "${TEMPLATE_ROOT}/packaging/web/buildpackage.py"
	exit $?
fi

resolve_path() {
	${PYTHON} -c "import os, sys; print(os.path.realpath(sys.argv[1]))" "$1"
}

fetch_web_engine() {
	if [ -z "${WEB_ENGINE_SOURCE}" ]; then
		return
	fi

	command -v curl >/dev/null 2>&1 || command -v wget >/dev/null 2>&1 || { echo >&2 "The web build requires curl or wget when WEB_ENGINE_SOURCE is set."; exit 1; }
	command -v unzip >/dev/null 2>&1 || { echo >&2 "The web build requires unzip when WEB_ENGINE_SOURCE is set."; exit 1; }

	require_variables "WEB_ENGINE_VERSION"

	current_web_engine_version=$(cat "${WEB_ENGINE_DIRECTORY}/VERSION" 2>/dev/null || true)
	if [ -f "${WEB_ENGINE_DIRECTORY}/VERSION" ] && [ "${current_web_engine_version}" = "${WEB_ENGINE_VERSION}" ]; then
		return
	fi

	echo "OpenRA browser engine version ${WEB_ENGINE_VERSION} is required."
	if [ -d "${WEB_ENGINE_DIRECTORY}" ]; then
		if [ "${current_web_engine_version}" != "" ]; then
			echo "Deleting browser engine version ${current_web_engine_version}."
		else
			echo "Deleting existing browser engine (unknown version)."
		fi

		rm -rf "${WEB_ENGINE_DIRECTORY}"
	fi

	web_engine_archive="engine-web.zip"
	web_engine_temp="./engine_web_temp"
	web_engine_source=$(WEB_ENGINE_VERSION="${WEB_ENGINE_VERSION}" WEB_ENGINE_SOURCE="${WEB_ENGINE_SOURCE}" sh -c 'eval "printf %s \"$WEB_ENGINE_SOURCE\""')

	echo "Downloading browser engine..."
	if command -v curl >/dev/null 2>&1; then
		curl -s -L -o "${web_engine_archive}" "${web_engine_source}" || exit 3
	else
		wget -cq "${web_engine_source}" -O "${web_engine_archive}" || exit 3
	fi

	refname=$(unzip -qql "${web_engine_archive}" | sed -n '1s/.* //p')
	rm -rf "${web_engine_temp}"
	mkdir "${web_engine_temp}"
	unzip -qq -d "${web_engine_temp}" "${web_engine_archive}"
	mv "${web_engine_temp}/${refname}" "${WEB_ENGINE_DIRECTORY}"
	rmdir "${web_engine_temp}"
	rm "${web_engine_archive}"

	if [ -f "${WEB_ENGINE_DIRECTORY}/Makefile" ]; then
		cd "${WEB_ENGINE_DIRECTORY}"
		make version VERSION="${WEB_ENGINE_VERSION}"
		cd "${TEMPLATE_ROOT}"
	fi
}

run_exporter() {
	if [ ! -z "${WEB_EXPORT_COMMAND}" ]; then
		SDK_ROOT="${TEMPLATE_ROOT}" \
		ENGINE_DIRECTORY="${WEB_ENGINE_ABS}" \
		MOD_ID="${MOD_ID}" \
		MOD_SEARCH_PATHS="${MOD_SEARCH_PATHS}" \
		WEB_OUTPUT_DIRECTORY="${WEB_OUTPUT_ABS}" \
		WEB_TARGETPLATFORM="${WEB_TARGETPLATFORM}" \
			sh -c "${WEB_EXPORT_COMMAND}"
		return
	fi

	if [ -x "${WEB_ENGINE_ABS}/packaging/web/buildpackage.sh" ]; then
		SDK_ROOT="${TEMPLATE_ROOT}" \
		MOD_ID="${MOD_ID}" \
		MOD_SEARCH_PATHS="${MOD_SEARCH_PATHS}" \
		WEB_OUTPUT_DIRECTORY="${WEB_OUTPUT_ABS}" \
		WEB_TARGETPLATFORM="${WEB_TARGETPLATFORM}" \
			"${WEB_ENGINE_ABS}/packaging/web/buildpackage.sh"
		return
	fi

	if [ -f "${WEB_ENGINE_ABS}/Makefile" ] && make -C "${WEB_ENGINE_ABS}" -qn web >/dev/null 2>&1; then
		make -C "${WEB_ENGINE_ABS}" \
			TARGETPLATFORM="${WEB_TARGETPLATFORM}" \
			MOD_ID="${MOD_ID}" \
			MOD_SEARCH_PATHS="${MOD_SEARCH_PATHS}" \
			WEB_OUTPUT_DIRECTORY="${WEB_OUTPUT_ABS}" \
			web
		return
	fi

	if [ -d "${WEB_ENGINE_ABS}/wwwroot" ]; then
		rm -rf "${WEB_OUTPUT_ABS}"
		mkdir -p "${WEB_OUTPUT_ABS}"
		cp -R "${WEB_ENGINE_ABS}/wwwroot/." "${WEB_OUTPUT_ABS}/"
		return
	fi

	if [ -d "${WEB_ENGINE_ABS}/bin/wwwroot" ]; then
		rm -rf "${WEB_OUTPUT_ABS}"
		mkdir -p "${WEB_OUTPUT_ABS}"
		cp -R "${WEB_ENGINE_ABS}/bin/wwwroot/." "${WEB_OUTPUT_ABS}/"
		return
	fi

	echo "No OpenRA browser exporter was found in ${WEB_ENGINE_ABS}."
	echo
	echo "Set WEB_ENGINE_DIRECTORY to a WASM-capable OpenRA engine checkout, or"
	echo "set WEB_ENGINE_SOURCE/WEB_ENGINE_VERSION to fetch one. If that engine uses"
	echo "custom build commands, set WEB_EXPORT_COMMAND in user.config."
	exit 1
}

stage_mod_files() {
	mkdir -p "${WEB_OUTPUT_ABS}/mods"
	rm -rf "${WEB_OUTPUT_ABS}/mods/${MOD_ID}"
	cp -R "${TEMPLATE_ROOT}/mods/${MOD_ID}" "${WEB_OUTPUT_ABS}/mods/${MOD_ID}"

	if [ -d "${WEB_OUTPUT_ABS}/mods/${MOD_ID}/bits/ui" ]; then
		# The browser build should use an HTML5 video overlay or skip the intro.
		# Avoid forcing the large desktop MP4 into every static export.
		rm -f "${WEB_OUTPUT_ABS}/mods/${MOD_ID}/bits/ui/hard-takeoff.mp4"
	fi

	if [ ! -z "${WEB_CONTENT_DIRECTORY}" ]; then
		WEB_CONTENT_ABS=$(resolve_path "${WEB_CONTENT_DIRECTORY}")
		if [ ! -d "${WEB_CONTENT_ABS}" ]; then
			echo "WEB_CONTENT_DIRECTORY does not exist: ${WEB_CONTENT_ABS}"
			exit 1
		fi

		mkdir -p "${WEB_OUTPUT_ABS}/Content"
		cp -R "${WEB_CONTENT_ABS}/." "${WEB_OUTPUT_ABS}/Content/"
	fi
}

cd "${TEMPLATE_ROOT}"
fetch_web_engine

if [ ! -d "${WEB_ENGINE_DIRECTORY}" ]; then
	echo "Browser engine directory not found: ${WEB_ENGINE_DIRECTORY}"
	echo
	echo "The desktop engine pinned by ENGINE_VERSION cannot run in the browser."
	echo "Configure WEB_ENGINE_DIRECTORY, or set WEB_ENGINE_SOURCE and WEB_ENGINE_VERSION"
	echo "to a WASM-capable OpenRA engine before running this script."
	exit 1
fi

command -v dotnet >/dev/null 2>&1 || { echo >&2 "The web build requires dotnet."; exit 1; }

WEB_ENGINE_ABS=$(resolve_path "${WEB_ENGINE_DIRECTORY}")
WEB_OUTPUT_ABS=$(resolve_path "${WEB_OUTPUT_DIRECTORY}")
MOD_SEARCH_PATHS="${TEMPLATE_ROOT}/mods,./mods"

echo "Building ${MOD_ID} mod assembly for ${WEB_TARGETPLATFORM}..."
dotnet build "${TEMPLATE_ROOT}/ExampleMod.sln" -c Release -p:TargetPlatform="${WEB_TARGETPLATFORM}" -p:EngineRootPath="${WEB_ENGINE_ABS}"

echo "Exporting OpenRA browser runtime..."
run_exporter

echo "Staging ${MOD_ID} mod files..."
stage_mod_files

echo "Web bundle written to ${WEB_OUTPUT_ABS}"
