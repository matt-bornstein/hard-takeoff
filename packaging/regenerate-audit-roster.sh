#!/bin/bash
# Regenerate packaging/artwork/hard-takeoff-roster-live.png - the live audit
# roster. Unlike regenerate-roster.sh (which renders a hand-curated dict),
# the audit script walks the actual mod data on disk: every actor with a
# Buildable: trait in the merged rules yaml, every label from the merged
# fluent files, every icon from the merged sequences. See
# packaging/audit-roster.py for details.
#
# Use this image to detect drift between the curated roster image and what
# the mod actually produces.
#
# Usage:
#   ./packaging/regenerate-audit-roster.sh
#   ./packaging/regenerate-audit-roster.sh -o /tmp/x.png
#   ROSTER_VENV=/path/to/venv ./packaging/regenerate-audit-roster.sh
#
# Prerequisites:
#   - python3
#   - The OpenRA engine fetched (`make` once at the repo root)
#   - RA content packages installed (run the mod once via launch-game.sh to
#     trigger the OpenRA installer prompt, so the stock SHP icons are
#     extractable via `./utility.sh --extract`)

set -o errexit -o pipefail || exit $?

PACKAGING_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "${PACKAGING_DIR}/.." && pwd)"
SCRIPT="${PACKAGING_DIR}/audit-roster.py"

if ! command -v python3 >/dev/null 2>&1; then
	echo >&2 "ERROR: python3 is required."
	exit 1
fi

if python3 -c 'import PIL' >/dev/null 2>&1; then
	PYTHON="python3"
else
	VENV_DIR="${ROSTER_VENV:-${REPO_ROOT}/.venv-roster}"
	if [ ! -x "${VENV_DIR}/bin/python3" ]; then
		echo "==> Creating venv at ${VENV_DIR} (one-time)"
		python3 -m venv "${VENV_DIR}"
	fi
	if ! "${VENV_DIR}/bin/python3" -c 'import PIL' >/dev/null 2>&1; then
		echo "==> Installing Pillow into ${VENV_DIR}"
		"${VENV_DIR}/bin/pip" install --quiet --upgrade pip
		"${VENV_DIR}/bin/pip" install --quiet pillow
	fi
	PYTHON="${VENV_DIR}/bin/python3"
fi

exec "${PYTHON}" "${SCRIPT}" "$@"
