#!/bin/bash
# Runs Hard Takeoff in a browser tab.
#
# The game renders into a virtual X display (Xvfb) using Mesa's software
# OpenGL rasterizer, x11vnc exports that display, and websockify/noVNC
# serves it as an interactive HTML5 canvas. Open the printed URL in any
# modern browser to play.
#
# Usage:
#   ./launch-browser.sh [extra OpenRA launch arguments...]
#
# Environment overrides:
#   WEB_PORT     HTTP port for the browser client      (default: 8080)
#   VNC_PORT     internal VNC port, localhost only     (default: 5900)
#   DISPLAY_NUM  X display number to use               (default: 99)
#   RESOLUTION   virtual screen size                   (default: 1280x800)
#   NOVNC_ROOT   path to the noVNC web assets          (autodetected)

set -e

TEMPLATE_LAUNCHER=$(python3 -c "import os; print(os.path.realpath('$0'))")
TEMPLATE_ROOT=$(dirname "${TEMPLATE_LAUNCHER}")
cd "${TEMPLATE_ROOT}"

# shellcheck source=mod.config
. "${TEMPLATE_ROOT}/mod.config"

WEB_PORT="${WEB_PORT:-8080}"
VNC_PORT="${VNC_PORT:-5900}"
DISPLAY_NUM="${DISPLAY_NUM:-99}"
RESOLUTION="${RESOLUTION:-1280x800}"
WIDTH="${RESOLUTION%x*}"
HEIGHT="${RESOLUTION#*x}"

err() { echo >&2 "error: $*"; }

# --- dependency checks -------------------------------------------------------

# .NET may live in ~/.dotnet when installed via dotnet-install.sh
if ! command -v dotnet >/dev/null 2>&1 && [ -x "${HOME}/.dotnet/dotnet" ]; then
	export DOTNET_ROOT="${HOME}/.dotnet"
	export PATH="${DOTNET_ROOT}:${PATH}"
fi

missing=""
command -v dotnet >/dev/null 2>&1 || command -v mono >/dev/null 2>&1 || missing="${missing} dotnet-sdk-6.0"
command -v Xvfb >/dev/null 2>&1 || missing="${missing} xvfb"
command -v x11vnc >/dev/null 2>&1 || missing="${missing} x11vnc"
command -v websockify >/dev/null 2>&1 || missing="${missing} websockify"

NOVNC_ROOT="${NOVNC_ROOT:-}"
if [ -z "${NOVNC_ROOT}" ]; then
	for candidate in /usr/share/novnc /usr/local/share/novnc /opt/novnc; do
		if [ -f "${candidate}/vnc.html" ]; then
			NOVNC_ROOT="${candidate}"
			break
		fi
	done
fi
[ -n "${NOVNC_ROOT}" ] || missing="${missing} novnc"

if [ -n "${missing}" ]; then
	err "missing dependencies:${missing}"
	err "on Debian/Ubuntu install them with:"
	err "  sudo apt-get install xvfb x11vnc novnc websockify"
	err "for .NET 6: https://dot.net/v1/dotnet-install.sh --channel 6.0"
	exit 1
fi

if [ ! -f "${ENGINE_DIRECTORY}/bin/OpenRA.dll" ]; then
	err "engine not built yet — run \`make\` first."
	exit 1
fi

# --- game content ------------------------------------------------------------
# Pre-fetch the freeware Red Alert assets so the game boots straight to the
# main menu. If this fails (e.g. no network) the in-game content installer
# still works from the browser.
CONTENT_DIR="${HOME}/.config/openra/Content/ra/v2"
QUICKINSTALL_SHA1="44241f68e69db9511db82cf83c174737ccda300b"
if [ ! -f "${CONTENT_DIR}/conquer.mix" ]; then
	echo "Red Alert content not found, downloading quickinstall package..."
	tmpzip=$(mktemp /tmp/ra-quickinstall.XXXXXX.zip)
	fetched=""
	mirrors=$(curl -fsSL --max-time 30 https://www.openra.net/packages/ra-quickinstall-mirrors.txt 2>/dev/null || true)
	for mirror in ${mirrors}; do
		echo "  trying ${mirror}"
		if curl -fSL --max-time 300 --max-redirs 10 -o "${tmpzip}" "${mirror}" 2>/dev/null; then
			actual=$(sha1sum "${tmpzip}" | cut -d' ' -f1)
			if [ "${actual}" = "${QUICKINSTALL_SHA1}" ]; then
				fetched="yes"
				break
			fi
			echo "  checksum mismatch, trying next mirror"
		fi
	done
	if [ -n "${fetched}" ]; then
		mkdir -p "${CONTENT_DIR}"
		unzip -o -q "${tmpzip}" -d "${CONTENT_DIR}"
		echo "Content installed to ${CONTENT_DIR}"
	else
		echo "Could not pre-fetch content; the in-game installer will handle it."
	fi
	rm -f "${tmpzip}"
fi

# --- process management ------------------------------------------------------
PIDS=""
cleanup() {
	trap - INT TERM EXIT
	for pid in ${PIDS}; do
		kill "${pid}" 2>/dev/null || true
	done
	wait 2>/dev/null || true
}
trap cleanup INT TERM EXIT

# Find a free display if the default is taken
while [ -e "/tmp/.X${DISPLAY_NUM}-lock" ] || [ -e "/tmp/.X11-unix/X${DISPLAY_NUM}" ]; do
	DISPLAY_NUM=$((DISPLAY_NUM + 1))
done

echo "Starting virtual display :${DISPLAY_NUM} (${RESOLUTION})..."
Xvfb ":${DISPLAY_NUM}" -screen 0 "${RESOLUTION}x24" -nolisten tcp &
PIDS="${PIDS} $!"

# Wait for the X server socket
for _ in $(seq 1 50); do
	[ -e "/tmp/.X11-unix/X${DISPLAY_NUM}" ] && break
	sleep 0.1
done

echo "Starting VNC server on localhost:${VNC_PORT}..."
x11vnc -display ":${DISPLAY_NUM}" -rfbport "${VNC_PORT}" -localhost -nopw \
	-forever -shared -noxdamage -repeat -quiet -bg -nolookup \
	-o /dev/null
# x11vnc -bg forks; find its pid so cleanup can kill it
PIDS="${PIDS} $(pgrep -f "x11vnc.*-rfbport ${VNC_PORT}" | head -n1)"

echo "Starting noVNC web client on port ${WEB_PORT}..."
websockify --web "${NOVNC_ROOT}" "${WEB_PORT}" "localhost:${VNC_PORT}" >/dev/null 2>&1 &
PIDS="${PIDS} $!"

echo
echo "=============================================================="
echo "  Hard Takeoff is starting. Play it in your browser at:"
echo
echo "  http://localhost:${WEB_PORT}/vnc.html?autoconnect=true&resize=scale"
echo
echo "  (If this machine is remote, forward the port first:"
echo "   ssh -L ${WEB_PORT}:localhost:${WEB_PORT} <host>)"
echo "=============================================================="
echo

# Run the game in the foreground; closing it tears everything down.
# - LIBGL_ALWAYS_SOFTWARE / GALLIUM_DRIVER: render with Mesa llvmpipe (no GPU needed)
# - ALSOFT_DRIVERS=null: OpenAL renders to a null device (VNC carries no audio)
DISPLAY=":${DISPLAY_NUM}" \
LIBGL_ALWAYS_SOFTWARE=1 \
GALLIUM_DRIVER=llvmpipe \
ALSOFT_DRIVERS=null \
	./launch-game.sh \
		Graphics.Mode=Windowed \
		"Graphics.WindowedSize=${WIDTH},${HEIGHT}" \
		"$@"
