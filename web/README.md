# Browser / WebAssembly build

Hard Takeoff can be staged as a static browser bundle with `make web` or
`./launch-web.sh`, but it needs an OpenRA engine checkout that already supports
WebAssembly. The desktop engine pinned by `ENGINE_VERSION` does not provide a
browser renderer, browser filesystem, managed Lua runtime, or WebRTC transport.

## Configure a browser-capable engine

Create `user.config` with either a local engine checkout:

```sh
WEB_ENGINE_DIRECTORY="/path/to/openra-browser-engine"
```

or a fetchable archive:

```sh
WEB_ENGINE_VERSION="your-browser-engine-ref"
WEB_ENGINE_SOURCE="https://github.com/your-org/OpenRA/archive/${WEB_ENGINE_VERSION}.zip"
```

The engine must expose one of these web export interfaces:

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

Red Alert's original `.mix` assets are not bundled by default because they have
separate redistribution requirements. If you have the rights to distribute a
content directory, set:

```sh
WEB_CONTENT_DIRECTORY="/path/to/content-root"
```

The directory contents are copied into `build/web/Content`.

## Browser-specific behavior

The native desktop intro player is skipped in browser builds. A web engine can
replace it with an HTML5 video overlay if desired; the packaged mod data omits
`mods/hardtakeoff/bits/ui/hard-takeoff.mp4` to avoid shipping the desktop-only
video by default.
