#!/bin/sh

set -e

if command -v python3 >/dev/null 2>&1; then
	PYTHON="python3"
else
	command -v python >/dev/null 2>&1 || { echo >&2 "The web launcher requires python."; exit 1; }
	PYTHON="python"
fi

SCRIPT=$(${PYTHON} -c "import os; print(os.path.realpath('$0'))")
TEMPLATE_ROOT=$(dirname "${SCRIPT}")

# shellcheck source=mod.config
. "${TEMPLATE_ROOT}/mod.config"

if [ -f "${TEMPLATE_ROOT}/user.config" ]; then
	# shellcheck source=user.config
	. "${TEMPLATE_ROOT}/user.config"
fi

WEB_OUTPUT_DIRECTORY="${WEB_OUTPUT_DIRECTORY:-./build/web}"
WEB_PORT="${WEB_PORT:-8080}"
WEB_OUTPUT_ABS=$(${PYTHON} -c "import os, sys; print(os.path.realpath(sys.argv[1]))" "${WEB_OUTPUT_DIRECTORY}")

cd "${TEMPLATE_ROOT}"
./packaging/web/buildpackage.sh

echo
echo "Serving Hard Takeoff browser build at http://localhost:${WEB_PORT}/"
echo "Press Ctrl+C to stop."
cd "${WEB_OUTPUT_ABS}"
exec "${PYTHON}" -m http.server "${WEB_PORT}"
