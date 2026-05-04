---
name: macOS Distribution
overview: Package Hard Takeoff as a local unsigned macOS DMG, including the mod, engine, native intro bridge, and bundled Red Alert content so users do not need to run Manage Content separately.
todos:
  - id: baseline-dmg
    content: Build the current unsigned macOS DMG with the existing packaging script and inspect the app bundle layout.
    status: in_progress
  - id: package-native-dylib
    content: Ensure `libHardTakeoffIntro.dylib` is copied into packaged macOS app architecture directories.
    status: pending
  - id: bundle-ra-content
    content: Copy local installed RA content into the app bundle during macOS packaging.
    status: pending
  - id: mount-bundled-content
    content: Update Hard Takeoff content package roots so bundled content is found before user support content fallback.
    status: pending
  - id: validate-packaged-app
    content: Mount the DMG and verify the app launches Hard Takeoff with intro and bundled content.
    status: pending
isProject: false
---

# macOS Packaging Plan

## Goal

Create a local unsigned macOS `.dmg` for Hard Takeoff that launches without requiring users to install Red Alert content separately. This will build on the existing SDK packaging script at `packaging/macos/buildpackage.sh`.

Important constraint: original Red Alert content may be copyrighted. Bundling it is technically possible, but only distribute that DMG if you have the right to redistribute the included assets. OpenRA’s public guidance expects users to install original content through Manage Content or original discs when needed: [OpenRA Game Content](https://github.com/OpenRA/OpenRA/wiki/Game-Content).

## Current Packaging Flow

The existing macOS packager already creates an app bundle and DMG:

- `packaging/package-all.sh` calls `packaging/macos/buildpackage.sh` on macOS.
- `packaging/macos/buildpackage.sh` builds `OpenRA - Hard Takeoff.app` and wraps it into `HardTakeoff-<tag>.dmg`.
- `mod.config` already has `MOD_ID="hardtakeoff"`, `PACKAGING_DISPLAY_NAME="Hard Takeoff"`, `PACKAGING_INSTALLER_NAME="HardTakeoff"`, and `PACKAGING_COPY_CNC_DLL="True"`.

```mermaid
flowchart LR
    build[make engine] --> packageScript[macOS buildpackage.sh]
    packageScript --> appBundle[Hard Takeoff app]
    appBundle --> dmg[Unsigned DMG]
    installedContent[Local RA Content] --> appBundle
```

## Implementation Steps

1. Make the current unsigned package build work first.
   - Run `make`.
   - Run `mkdir -p build/macos`.
   - Run `./packaging/macos/buildpackage.sh dev-local "$PWD/build/macos"`.
   - Confirm the DMG appears as `build/macos/HardTakeoff-dev-local.dmg`.

2. Ensure the native intro bridge is packaged.
   - The native bridge is built by `OpenRA.Mods.Example/OpenRA.Mods.Example.csproj` into `libHardTakeoffIntro.dylib`.
   - Verify `dotnet publish` copies the `.dylib` into both macOS app architecture directories used by `packaging/macos/buildpackage.sh`.
   - If not, add an explicit publish/package copy step so `libHardTakeoffIntro.dylib` lands beside `OpenRA.Mods.Example.dll` in:
     - `Contents/MacOS/arm64/`
     - `Contents/MacOS/x86_64/`
   - Do not rely only on `engine/bin/libHardTakeoffIntro.dylib` for packaged apps.

3. Bundle installed RA content into the app.
   - Source content from local installed files under `~/Library/Application Support/OpenRA/Content/ra/v2/`.
   - Copy required packages into the app bundle during packaging, for example under `Contents/Resources/Content/ra/v2/`.
   - Include at least the current required set from `mods/hardtakeoff/mod.yaml`: `allies.mix`, `conquer.mix`, `interior.mix`, `lores.mix`, `hires.mix`, `local.mix`, `russian.mix`, `snow.mix`, `sounds.mix`, `speech.mix`, `temperat.mix`, `expand/*`, and `cnc/desert.mix`.
   - Optional content such as `movies/`, `scores.mix`, and `general.mix` can also be bundled if desired.

4. Teach Hard Takeoff to find bundled content before falling back to user-installed content.
   - Current manifest content root is `~^SupportDir|Content/ra/v2/: content` in `mods/hardtakeoff/mod.yaml`.
   - Add or modify a package root so the packaged app can mount bundled content first, likely via an app-resource-relative path such as `^EngineDir|Content/ra/v2/: content` or the correct packaged resource equivalent after inspecting the generated app layout.
   - Keep `~^SupportDir|Content/ra/v2/: content` as fallback so local development still works.
   - Validate that `ContentInstallerFileSystem` no longer hands off to `ra-content` when the bundled content exists.

5. Preserve local development behavior.
   - Do not break `./launch-game.sh` from the repo checkout.
   - Keep `ContentInstallerFileSystem` or equivalent fallback behavior for developers who have content in the normal OpenRA support directory.
   - Avoid hardcoding your machine-specific absolute paths into `mod.yaml`.

6. Build and inspect the app bundle.
   - Mount the generated DMG.
   - Open the app from the mounted volume.
   - Confirm it launches Hard Takeoff, plays the native intro, and reaches the main menu without opening Manage Content or switching to stock RA.
   - Confirm `OpenAI` and `Anthropic` are available as the only selectable factions.

7. Document the unsigned distribution caveat.
   - For local unsigned builds, users may need right-click -> Open or Gatekeeper override.
   - Signed/notarized distribution can be added later using the existing `MACOS_DEVELOPER_*` environment variables in `packaging/macos/buildpackage.sh`.

## Validation Checklist

- `make` succeeds.
- `./utility.sh --check-yaml` succeeds.
- `./packaging/macos/buildpackage.sh dev-local "$PWD/build/macos"` succeeds.
- DMG mounts cleanly.
- App launches without requiring Manage Content.
- App does not switch from `hardtakeoff` to stock `ra`.
- Native intro video plays in-app on macOS.
- Intro skip with Enter/Escape/Space still works.
- App works on the same machine outside the repo checkout, from the mounted DMG.

## Risks

- Bundling RA content may not be legally redistributable unless you have explicit rights.
- The app bundle path used for packaged resources may differ from development paths; verify with the generated `.app` layout before finalizing `mod.yaml` paths.
- `libHardTakeoffIntro.dylib` needs to be included in the packaged app and may need signing later if moving to notarized builds.
- GitHub may reject or warn on large bundled media/content if committed directly; prefer generated packaging artifacts outside source control.