#!/bin/bash
# Regenerate packaging/artwork/hard-takeoff-roster.png — a single image showing
# every unit, building, and support power each consolidated faction (OpenAI /
# Anthropic) can produce, using the same icons the player clicks in the
# in-game sidebar.
#
# This wrapper just makes sure Pillow is available (in a local .venv if
# needed) and then invokes packaging/build-roster.py. The Python script does
# the actual work: extracting RA sprites via OpenRA.Utility, then composing
# the layout.
#
# NOTE TO AI AGENTS / FUTURE MAINTAINERS:
# The roster is a hand-curated list embedded in packaging/build-roster.py
# (the OPENAI and ANTHROPIC dicts near the top of the file). It does NOT
# auto-discover new icons / units / buildings from the mod yaml.
#
# Before running this script, audit the mod for assets the roster doesn't
# know about yet:
#   - new infantry / buildings added under mods/hardtakeoff/rules/
#   - new icons added under mods/hardtakeoff/bits/icons/
#   - support-power renames in mods/hardtakeoff/fluent/rules.ftl
# Any new ones must be appended to the OPENAI / ANTHROPIC dicts in
# build-roster.py BEFORE regenerating, otherwise the roster image will be
# stale even though the script reports success.
#
# Usage:
#   ./packaging/regenerate-roster.sh                # write to default location
#   ./packaging/regenerate-roster.sh --help         # forwarded to the Python
#   ./packaging/regenerate-roster.sh -o /tmp/x.png  # custom output path
#   ROSTER_VENV=/path/to/venv ./packaging/regenerate-roster.sh
#
# Prerequisites:
#   - python3
#   - The OpenRA engine fetched (`make` once at the repo root)
#   - RA content packages installed (run the mod once to trigger the
#     OpenRA installer prompt, or have ~/Library/Application Support/OpenRA
#     /Content/ra/v2/*.mix already present)

set -o errexit -o pipefail || exit $?

PACKAGING_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "${PACKAGING_DIR}/.." && pwd)"
SCRIPT="${PACKAGING_DIR}/build-roster.py"

if ! command -v python3 >/dev/null 2>&1; then
	echo >&2 "ERROR: python3 is required."
	exit 1
fi

# If Pillow is already importable from the system python3, just use it.
# Otherwise, build a tiny venv at .venv-roster/ and install Pillow there.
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
