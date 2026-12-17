#!/bin/sh

set -eu

if command -v python3 >/dev/null 2>&1; then
	PYTHON="python3"
else
	command -v python >/dev/null 2>&1 || { echo >&2 "The OpenRA browser launcher requires python."; exit 1; }
	PYTHON="python"
fi

ROOT=$(${PYTHON} -c "import os; print(os.path.dirname(os.path.realpath('$0')))")
DISPLAY_NUM=${DISPLAY_NUM:-99}
DISPLAY=":${DISPLAY_NUM}"
GEOMETRY=${GEOMETRY:-1280x720x24}
WINDOW_SIZE=$(printf "%s" "${GEOMETRY}" | sed 's/x[0-9][0-9]*$//' | tr x ,)
VNC_PORT=${VNC_PORT:-5900}
WEB_HOST=${WEB_HOST:-0.0.0.0}
WEB_PORT=${WEB_PORT:-6080}
SUPPORT_DIR=${SUPPORT_DIR:-${ROOT}/Support/browser}
LOG_DIR=${LOG_DIR:-/tmp/hardtakeoff-browser-run}

require_command() {
	command -v "$1" >/dev/null 2>&1 || { echo >&2 "Missing required command: $1"; exit 1; }
}

ensure_dotnet_path() {
	if command -v dotnet >/dev/null 2>&1; then
		return 0
	fi

	if [ -x "${HOME}/.dotnet/dotnet" ]; then
		export DOTNET_ROOT="${HOME}/.dotnet"
		export PATH="${DOTNET_ROOT}:${PATH}"
		return 0
	fi
}

find_novnc() {
	for candidate in \
		"${NOVNC_WEB:-}" \
		/usr/local/novnc/noVNC-1.2.0 \
		/usr/local/share/novnc \
		/usr/share/novnc
	do
		if [ -n "${candidate}" ] && [ -f "${candidate}/vnc.html" ]; then
			printf "%s" "${candidate}"
			return 0
		fi
	done

	echo >&2 "Unable to find noVNC assets. Set NOVNC_WEB to a directory containing vnc.html."
	exit 1
}

wait_for_port() {
	host=$1
	port=$2
	name=$3

	${PYTHON} - "$host" "$port" "$name" <<'PY'
import socket
import sys
import time

host, port, name = sys.argv[1], int(sys.argv[2]), sys.argv[3]
deadline = time.time() + 15
while time.time() < deadline:
	try:
		with socket.create_connection((host, port), timeout=0.5):
			sys.exit(0)
	except OSError:
		time.sleep(0.25)

print(f"{name} did not start on {host}:{port}", file=sys.stderr)
sys.exit(1)
PY
}

install_ra_quick_content() {
	${PYTHON} - "${ROOT}" "${SUPPORT_DIR}" <<'PY'
import hashlib
import os
import sys
import tempfile
import urllib.request
import zipfile

root = sys.argv[1]
support_dir = os.path.abspath(sys.argv[2])
downloads_yaml = os.path.join(root, "engine", "mods", "ra-content", "installer", "downloads.yaml")

expected_sha1 = None
mirror_list = None
extract = []
in_quickinstall = False
in_extract = False

with open(downloads_yaml, encoding="utf-8") as f:
	for raw_line in f:
		line = raw_line.rstrip("\n")
		if line.startswith("quickinstall:"):
			in_quickinstall = True
			continue

		if in_quickinstall and line and not line[0].isspace():
			break

		if not in_quickinstall:
			continue

		stripped = line.strip()
		if stripped.startswith("SHA1:"):
			expected_sha1 = stripped.split(":", 1)[1].strip()
		elif stripped.startswith("MirrorList:"):
			mirror_list = stripped.split(":", 1)[1].strip()
		elif stripped == "Extract:":
			in_extract = True
		elif in_extract and ":" in stripped:
			dest, source = stripped.split(":", 1)
			dest = dest.strip()
			source = source.strip()
			if dest.startswith("^SupportDir|"):
				dest = os.path.join(support_dir, dest[len("^SupportDir|"):])
			extract.append((dest, source))

missing = [dest for dest, _ in extract if not os.path.exists(dest)]
if not missing:
	print("Red Alert quick install content is already present.")
	sys.exit(0)

if not expected_sha1 or not mirror_list or not extract:
	raise SystemExit("Could not parse Red Alert quick install metadata.")

print("Installing Red Alert quick install content...")
with urllib.request.urlopen(mirror_list, timeout=30) as response:
	mirrors = [
		line.strip()
		for line in response.read().decode("utf-8").splitlines()
		if line.strip() and not line.strip().startswith("#")
	]

if not mirrors:
	raise SystemExit(f"No mirrors listed by {mirror_list}")

archive = os.path.join(tempfile.gettempdir(), "openra-ra-quickinstall.zip")
last_error = None
for url in mirrors:
	try:
		print(f"Downloading {url}")
		with urllib.request.urlopen(url, timeout=120) as response, open(archive, "wb") as out:
			while True:
				chunk = response.read(1024 * 1024)
				if not chunk:
					break
				out.write(chunk)
		actual_sha1 = hashlib.sha1(open(archive, "rb").read()).hexdigest()
		if actual_sha1 != expected_sha1:
			raise RuntimeError(f"SHA1 mismatch: expected {expected_sha1}, got {actual_sha1}")
		break
	except Exception as e:
		last_error = e
else:
	raise SystemExit(f"Unable to download Red Alert quick install content: {last_error}")

with zipfile.ZipFile(archive) as zf:
	names = set(zf.namelist())
	for dest, source in extract:
		if source not in names:
			raise SystemExit(f"{source} is missing from {archive}")
		os.makedirs(os.path.dirname(dest), exist_ok=True)
		with zf.open(source) as src, open(dest, "wb") as out:
			while True:
				chunk = src.read(1024 * 1024)
				if not chunk:
					break
				out.write(chunk)

print(f"Installed Red Alert quick install content to {support_dir}.")
PY
}

cleanup() {
	for pid in ${GAME_PID:-} ${WEBSOCKIFY_PID:-} ${X11VNC_PID:-} ${OPENBOX_PID:-} ${XVFB_PID:-}; do
		if [ -n "${pid}" ] && kill -0 "${pid}" >/dev/null 2>&1; then
			kill "${pid}" >/dev/null 2>&1 || true
		fi
	done
}

trap cleanup EXIT INT TERM

require_command Xvfb
require_command x11vnc
require_command websockify
require_command openbox
ensure_dotnet_path
NOVNC_WEB=$(find_novnc)

cd "${ROOT}"
mkdir -p "${SUPPORT_DIR}" "${LOG_DIR}"

if [ ! -f engine/bin/OpenRA.dll ] || [ ! -f engine/VERSION ] || [ "$(sed -n 's/^ENGINE_VERSION="\([^"]*\)"/\1/p' mod.config)" != "$(sed -n '1p' engine/VERSION 2>/dev/null || true)" ]; then
	echo "Required engine build not found; running make first."
	export DOTNET_NUGET_SIGNATURE_VERIFICATION=${DOTNET_NUGET_SIGNATURE_VERIFICATION:-false}
	make
fi

if [ "${AUTO_INSTALL_RA_CONTENT:-1}" != "0" ]; then
	install_ra_quick_content
fi

echo "Starting virtual display ${DISPLAY} (${GEOMETRY})..."
Xvfb "${DISPLAY}" -screen 0 "${GEOMETRY}" -nolisten tcp -ac >"${LOG_DIR}/xvfb.log" 2>&1 &
XVFB_PID=$!

echo "Starting window manager..."
DISPLAY="${DISPLAY}" openbox >"${LOG_DIR}/openbox.log" 2>&1 &
OPENBOX_PID=$!
sleep 1

echo "Starting VNC bridge on localhost:${VNC_PORT}..."
x11vnc -display "${DISPLAY}" -localhost -forever -shared -nopw -rfbport "${VNC_PORT}" -quiet >"${LOG_DIR}/x11vnc.log" 2>&1 &
X11VNC_PID=$!
wait_for_port 127.0.0.1 "${VNC_PORT}" x11vnc

echo "Starting noVNC web client on ${WEB_HOST}:${WEB_PORT}..."
websockify --web "${NOVNC_WEB}" "${WEB_HOST}:${WEB_PORT}" "127.0.0.1:${VNC_PORT}" >"${LOG_DIR}/websockify.log" 2>&1 &
WEBSOCKIFY_PID=$!
wait_for_port 127.0.0.1 "${WEB_PORT}" websockify

echo
echo "Hard Takeoff is available in your browser:"
echo "  http://localhost:${WEB_PORT}/vnc.html?autoconnect=1&resize=remote"
echo
echo "Runtime logs: ${LOG_DIR}"
echo "Press Ctrl+C to stop the browser session."
echo

export DISPLAY
export SDL_AUDIODRIVER=${SDL_AUDIODRIVER:-dummy}
export LIBGL_ALWAYS_SOFTWARE=${LIBGL_ALWAYS_SOFTWARE:-1}
export HARDTAKEOFF_SKIP_INTRO=${HARDTAKEOFF_SKIP_INTRO:-1}

"${ROOT}/launch-game.sh" \
	Engine.SupportDir="${SUPPORT_DIR}" \
	Graphics.Mode=Windowed \
	Graphics.WindowedSize="${WINDOW_SIZE}" \
	"$@" >"${LOG_DIR}/openra.log" 2>&1 &
GAME_PID=$!

wait "${GAME_PID}"
