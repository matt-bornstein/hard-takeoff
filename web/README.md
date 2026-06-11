# Browser / WebAssembly build

Hard Takeoff can be staged as a static browser bundle with `make web` or
`./launch-web.sh`. The default path mirrors the public OpenRA.Web runtime used
by the browser demo from the porting write-up, then overlays the Hard Takeoff
mod into the browser virtual filesystem bundle.

The desktop engine pinned by `ENGINE_VERSION` still does not provide a browser
renderer, browser filesystem, managed Lua runtime, or WebRTC transport. The web
build therefore uses the `WEB_OPENRA_WEB_BASE_URL` runtime configured in
`mod.config`.

## Default runtime

By default:

```sh
WEB_RUNTIME_SOURCE="rosebud-openra"
WEB_OPENRA_WEB_BASE_URL="https://playground-gateway-v2-snduoq54tq-uc.a.run.app/api/server/b19517d4-14e6-4e0a-856c-3b85cc694aa4"
```

`packaging/web/buildpackage.py` downloads:

- the Blazor/.NET WebAssembly runtime (`_framework/*.wasm`, `.js`, `.dat`)
- the OpenRA.Web host page and JS interop files
- Red Alert browser content (`assets/content-bundle.bin`)
- the upstream RA/common mod bundle (`assets/mods-bundle.bin`)

It then appends a browser-transformed `mods/hardtakeoff` package to the mod
bundle and writes `boot-config.json` with `modId: hardtakeoff`.

## Optional custom browser engine

Set this in `user.config` to use a local or fetchable browser-capable OpenRA
engine instead of the mirrored public runtime:

```sh
WEB_RUNTIME_SOURCE="custom-engine"
```

Then configure either a local engine checkout:

```sh
WEB_ENGINE_DIRECTORY="/path/to/openra-browser-engine"
```

or a fetchable archive:

```sh
WEB_ENGINE_VERSION="your-browser-engine-ref"
WEB_ENGINE_SOURCE="https://github.com/your-org/OpenRA/archive/${WEB_ENGINE_VERSION}.zip"
```

The custom engine must expose one of these web export interfaces:

1. `packaging/web/buildpackage.sh`
2. a `make web` target
3. a prebuilt `wwwroot` or `bin/wwwroot`
4. a custom command supplied through `WEB_EXPORT_COMMAND`

`WEB_EXPORT_COMMAND` runs from the SDK root with these environment variables:

- `SDK_ROOT`
- `ENGINE_DIRECTORY`
- `MOD_ID`
- `MOD_SEARCH_PATHS`
- `WEB_OUTPUT_DIRECTORY`
- `WEB_TARGETPLATFORM`

## Build

```sh
make web
```

The bundle is written to `build/web` by default. Override this with
`WEB_OUTPUT_DIRECTORY`.

## Run locally

```sh
./launch-web.sh
```

This builds the bundle and serves it at `http://localhost:8080/`. Set
`WEB_PORT` to choose a different port.

## Content

The default mirrored runtime includes the same Red Alert browser content bundle
as the public demo. Be mindful that Red Alert's original `.mix` assets have
separate redistribution requirements before publishing the generated bundle.

For custom-engine builds, if you have the rights to distribute a content
directory, set:

```sh
WEB_CONTENT_DIRECTORY="/path/to/content-root"
```

The directory contents are copied into `build/web/Content`.

## Browser-specific behavior

The native desktop intro player is skipped in browser builds. The packaged mod
data omits `mods/hardtakeoff/bits/ui/hard-takeoff.mp4` to avoid shipping the
desktop-only video by default.

The public OpenRA.Web runtime does not include this SDK's
`OpenRA.Mods.Example` assembly. For the default browser bundle only, the
packager transforms `mods/hardtakeoff` to remove traits implemented by that
assembly:

- `GrantPrerequisiteOnActorCount`
- `GrantPrerequisiteOnPositivePower`
- `PlaysGlobalSpeechOnAddedToWorld`
- `PlaysGlobalSpeechOnProductionStarted`
- `HardTakeoffLoadScreen`

The browser overlay keeps the reskin playable and maps the AGI path to
Tech Center -> RSI Nexus -> living commando. The full desktop AGI count/power
gates remain unchanged in the source mod and desktop builds.

## Smoke test

Build and serve:

```sh
make web
./launch-web.sh
```

Then open:

```text
http://localhost:8080/?smoke=1
```

The smoke mode should stage the WASM runtime, content, and mod bundle, then
initialize `hardtakeoff`. A browser must support WebGL2. In headless CI
environments without WebGL2, the runtime will reach OpenRA engine initialization
and fail with `WebGL2 not supported`.
