#!/bin/bash
# Regenerate the macOS DMG artwork (app icon PNGs + DMG window background)
# from two master images.
#
# Master inputs (re-runnable from any size; aspect-handled automatically):
#   packaging/artwork/source/icon-master.png         - app icon master (any aspect, ideally square or wider)
#   packaging/artwork/source/dmg-background-master.png - DMG window background master (any aspect, ideally 4:3 or wider)
#
# Outputs (consumed by packaging/macos/buildpackage.sh):
#   packaging/artwork/icon_{16,32,64,128,256,512}x{...}.png
#   packaging/artwork/macos-background.png      (600x450)
#   packaging/artwork/macos-background-2x.png   (1200x900)
#
# Usage:
#   ./packaging/macos/regenerate-artwork.sh
#
# Customisation:
#   ICON_PAD_COLOR=RRGGBB   pad colour for icon letterboxing (default: 0F0F18, dark slate)

set -o errexit -o pipefail || exit $?

if [[ "$OSTYPE" != "darwin"* ]]; then
	echo >&2 "regenerate-artwork.sh requires macOS (uses sips)."
	exit 1
fi

command -v sips >/dev/null 2>&1 || { echo >&2 "regenerate-artwork.sh requires sips (built-in on macOS)."; exit 1; }

PACKAGING_DIR="$(cd "$(dirname "$0")" && pwd)"
ARTWORK_DIR="${PACKAGING_DIR}/../artwork"
SOURCE_DIR="${ARTWORK_DIR}/source"
ICON_MASTER="${SOURCE_DIR}/icon-master.png"
BG_MASTER="${SOURCE_DIR}/dmg-background-master.png"
ICON_PAD_COLOR="${ICON_PAD_COLOR:-0F0F18}"

if [ ! -f "${ICON_MASTER}" ]; then
	echo >&2 "Missing icon master: ${ICON_MASTER}"
	exit 1
fi
if [ ! -f "${BG_MASTER}" ]; then
	echo >&2 "Missing DMG background master: ${BG_MASTER}"
	exit 1
fi

WORK_DIR="$(mktemp -d -t hardtakeoff-artwork)"
trap 'rm -rf "${WORK_DIR}"' EXIT

echo "Source masters:"
sips -g pixelWidth -g pixelHeight "${ICON_MASTER}" "${BG_MASTER}" 2>/dev/null | grep -E "(pixel|/)"

##############################################################################
# App icon: centre-crop the master to a 1024x1024 square (so the central
# composition is preserved at full bleed, no letterbox bars), then downsample
# to all sizes used by buildpackage.sh's iconset assembler.
#
# Note: this assumes the master is at least 1024x1024 in both dimensions and
# that the meaningful icon composition is centred. If you supply a smaller
# master, sips --cropToHeightWidth will pad with the default colour, which is
# probably not what you want — make masters at least 1024x1024.
##############################################################################
echo
echo "==> Building app icon"

ICON_SRC_W=$(sips -g pixelWidth "${ICON_MASTER}" | awk '/pixelWidth/ {print $2}')
ICON_SRC_H=$(sips -g pixelHeight "${ICON_MASTER}" | awk '/pixelHeight/ {print $2}')
if [ "${ICON_SRC_W}" -lt 1024 ] || [ "${ICON_SRC_H}" -lt 1024 ]; then
	echo "  WARNING: icon master is smaller than 1024 in at least one dimension (${ICON_SRC_W}x${ICON_SRC_H}); padding with ${ICON_PAD_COLOR}"
fi

sips --cropToHeightWidth 1024 1024 --padColor "${ICON_PAD_COLOR}" \
	"${ICON_MASTER}" --out "${ARTWORK_DIR}/icon_1024x1024.png" >/dev/null

for SIZE in 512 256 128 64 32 16; do
	sips -z "${SIZE}" "${SIZE}" "${ARTWORK_DIR}/icon_1024x1024.png" \
		--out "${ARTWORK_DIR}/icon_${SIZE}x${SIZE}.png" >/dev/null
	echo "  wrote icon_${SIZE}x${SIZE}.png"
done
echo "  wrote icon_1024x1024.png"

##############################################################################
# DMG background: crop to 4:3 aspect (matches the 600x450 window), then
# emit 1x and 2x flavours used by tiffutil -cathidpicheck.
##############################################################################
echo
echo "==> Building DMG window background"

# Read source dimensions and compute a 4:3 (1.333...) crop centred horizontally.
SRC_W=$(sips -g pixelWidth "${BG_MASTER}" | awk '/pixelWidth/ {print $2}')
SRC_H=$(sips -g pixelHeight "${BG_MASTER}" | awk '/pixelHeight/ {print $2}')

# Target aspect 4:3. Decide whether we crop width (source wider than 4:3) or
# crop height (source taller than 4:3). sips --cropToHeightWidth crops about
# the centre.
TARGET_RATIO_NUM=4
TARGET_RATIO_DEN=3
SRC_RATIO_NUM=$((SRC_W * TARGET_RATIO_DEN))
SRC_RATIO_DEN=$((SRC_H * TARGET_RATIO_NUM))
if [ "${SRC_RATIO_NUM}" -gt "${SRC_RATIO_DEN}" ]; then
	# Source is wider than 4:3 → crop width to (height * 4/3)
	CROP_H=${SRC_H}
	CROP_W=$((SRC_H * TARGET_RATIO_NUM / TARGET_RATIO_DEN))
else
	# Source is taller than 4:3 → crop height to (width * 3/4)
	CROP_W=${SRC_W}
	CROP_H=$((SRC_W * TARGET_RATIO_DEN / TARGET_RATIO_NUM))
fi

echo "  cropping ${SRC_W}x${SRC_H} centre to ${CROP_W}x${CROP_H} (4:3)"
sips --cropToHeightWidth "${CROP_H}" "${CROP_W}" "${BG_MASTER}" \
	--out "${WORK_DIR}/bg-cropped.png" >/dev/null

# The "design" portion of the background is sized to fit the default DMG window
# bounds (600x450 logical pixels). Finder anchors the picture at the top-left
# of the window content area at native resolution; if the user resizes the
# window larger, anything beyond the picture's bounds reverts to Finder's
# system default (light gray). To avoid that jarring matte, we build a final
# image that is 3x the design size with black filling the right and bottom,
# composited via ImageMagick (sips --padToHeightWidth pads symmetrically and
# can't anchor at top-left).
DESIGN_W_1X=600
DESIGN_H_1X=450
DESIGN_W_2X=1200
DESIGN_H_2X=900
MATTE_SCALE="${BG_MATTE_SCALE:-3}"
MATTE_COLOR="${BG_MATTE_COLOR:-#000000}"
FINAL_W_1X=$((DESIGN_W_1X * MATTE_SCALE))
FINAL_H_1X=$((DESIGN_H_1X * MATTE_SCALE))
FINAL_W_2X=$((DESIGN_W_2X * MATTE_SCALE))
FINAL_H_2X=$((DESIGN_H_2X * MATTE_SCALE))

if ! command -v magick >/dev/null 2>&1; then
	echo >&2 "ERROR: ImageMagick (magick) is required to build the matte-extended background."
	echo >&2 "       Install it with: brew install imagemagick"
	exit 1
fi

# Resize the cropped 4:3 master down to the design size, then composite onto
# a black canvas 3x the design dimensions with the design anchored top-left.
sips -z "${DESIGN_H_2X}" "${DESIGN_W_2X}" "${WORK_DIR}/bg-cropped.png" \
	--out "${WORK_DIR}/bg-design-2x.png" >/dev/null
sips -z "${DESIGN_H_1X}" "${DESIGN_W_1X}" "${WORK_DIR}/bg-cropped.png" \
	--out "${WORK_DIR}/bg-design-1x.png" >/dev/null

magick -size "${FINAL_W_2X}x${FINAL_H_2X}" "canvas:${MATTE_COLOR}" \
	"${WORK_DIR}/bg-design-2x.png" -gravity NorthWest -composite \
	"${ARTWORK_DIR}/macos-background-2x.png"
echo "  wrote macos-background-2x.png (${FINAL_W_2X}x${FINAL_H_2X}, design ${DESIGN_W_2X}x${DESIGN_H_2X} top-left, matte ${MATTE_COLOR})"

magick -size "${FINAL_W_1X}x${FINAL_H_1X}" "canvas:${MATTE_COLOR}" \
	"${WORK_DIR}/bg-design-1x.png" -gravity NorthWest -composite \
	"${ARTWORK_DIR}/macos-background.png"
echo "  wrote macos-background.png (${FINAL_W_1X}x${FINAL_H_1X}, design ${DESIGN_W_1X}x${DESIGN_H_1X} top-left, matte ${MATTE_COLOR})"

echo
echo "Done. Re-run ./packaging/macos/buildpackage.sh to bake the new artwork into the DMG."
