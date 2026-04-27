# Original RA Faction UI Images

These files were extracted from the base Red Alert mod so they can be viewed and edited for the OpenAI/Anthropic faction UI. The original full image sheets are in `full-sheets/`; easier-to-edit crops are in `crops/`.

## Full Sheets

- `full-sheets/sidebar.png` - Source sheet for Allied/Soviet sidebars, command button frames, observer sidebar frames, support-power overlay frames, and money/sidebar strips.
- `full-sheets/glyphs.png` - Source sheet for faction flags and many small UI glyphs.
- `full-sheets/glyphs-2x.png` - High-DPI glyph source sheet.
- `full-sheets/glyphs-3x.png` - High-DPI glyph source sheet.
- `full-sheets/loadscreen.png` - Source sheet for the RA logo and loadscreen stripe.
- `full-sheets/loadscreen-2x.png` - High-DPI loadscreen source sheet.
- `full-sheets/loadscreen-3x.png` - High-DPI loadscreen source sheet.
- `full-sheets/dialog.png` - General RA dialog source sheet; included for completeness, but not currently known to contain faction-specific art.

## Faction Flags

These come from `glyphs.png` and are referenced by the `flags` image collection in `engine/mods/ra/chrome.yaml`.

- `crops/flag-allies.png` - Allies side flag; likely base for OpenAI.
- `crops/flag-soviet.png` - Soviet side flag; likely base for Anthropic.
- `crops/flag-england.png` - Former Allied subfaction flag.
- `crops/flag-france.png` - Former Allied subfaction flag.
- `crops/flag-germany.png` - Former Allied subfaction flag.
- `crops/flag-russia.png` - Former Soviet subfaction flag.
- `crops/flag-ukraine.png` - Former Soviet subfaction flag.
- `crops/flag-RandomAllies.png` - Random Allied flag.
- `crops/flag-RandomSoviet.png` - Random Soviet flag.
- `crops/flag-Random.png` - Random/spectator flag source.
- `crops/flag-spectator.png` - Same source region as `flag-Random.png`.
- `crops/flag-spain.png`, `crops/flag-turkey.png`, `crops/flag-greece.png` - Extra RA flags still present in the sheet.

## Player Sidebar Art

These come from `sidebar.png` and are used through `AddFactionSuffixLogic` plus `FactionSuffix-*` mappings in `engine/mods/ra/metrics.yaml`.

- `crops/allies-sidebar-radar.png` - Allied radar frame.
- `crops/allies-sidebar-background-top.png` - Allied top/background sidebar area.
- `crops/allies-sidebar-moneybin.png` - Allied money strip.
- `crops/allies-sidebar-iconbg.png` - Allied production icon background.
- `crops/allies-sidebar-iconrow.png` - Shared icon row.
- `crops/allies-sidebar-bottom.png` - Shared bottom strip.
- `crops/allies-sidebar-supportoverlay.png` - Allied support-power overlay.
- `crops/soviet-sidebar-radar.png` - Soviet radar frame.
- `crops/soviet-sidebar-background-top.png` - Soviet top/background sidebar area.
- `crops/soviet-sidebar-moneybin.png` - Soviet money strip.
- `crops/soviet-sidebar-iconbg.png` - Soviet production icon background.
- `crops/soviet-sidebar-iconrow.png` - Shared icon row.
- `crops/soviet-sidebar-bottom.png` - Shared bottom strip.
- `crops/soviet-sidebar-supportoverlay.png` - Soviet support-power overlay.

## Faction-Tinted Buttons

These are panel/button source regions from `sidebar.png`. They are used by sidebar buttons and command buttons with Allied/Soviet suffixes.

- `crops/allies-button-normal.png`
- `crops/allies-button-hover.png`
- `crops/allies-button-highlighted.png`
- `crops/allies-button-highlighted-hover.png`
- `crops/allies-button-disabled.png`
- `crops/soviet-button-normal.png`
- `crops/soviet-button-hover.png`
- `crops/soviet-button-highlighted.png`
- `crops/soviet-button-highlighted-hover.png`

## Observer Sidebar Art

Not faction-specific, but it displays player flags and uses the same RA sidebar sheet.

- `crops/observer-sidebar-background.png`
- `crops/observer-sidebar-bottom.png`
- `crops/observer-replay-bottom.png`
- `crops/observer-button-normal.png`
- `crops/observer-button-hover.png`

## Loadscreen / Logo

These come from `loadscreen.png` and are used by `engine/mods/ra/chrome/gamesave-loading.yaml` and the RA load screen.

- `crops/ra-logo.png` - Main 256x256 Red Alert logo.
- `crops/ra-loadscreen-stripe-source.png` - Source panel region for the loadscreen stripe.

## Likely Customization Targets

For the current two-faction Hard Takeoff mod, the highest-value replacements are:

- OpenAI flag: start from `crops/flag-allies.png`.
- Anthropic flag: start from `crops/flag-soviet.png`.
- OpenAI sidebar/button theme: start from the `allies-*` sidebar and button crops.
- Anthropic sidebar/button theme: start from the `soviet-*` sidebar and button crops.
- Main logo/loadscreen: start from `crops/ra-logo.png` and `crops/ra-loadscreen-stripe-source.png`.
