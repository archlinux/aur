# Changelog

All the changes made to runa are documented here.

## [0.17.0] - 2027-01-02

#### Native pixel image previews via `cfi` and faster directory caching.

### Added
- Added native pixel image previews in the preview pane via external [`cfi`](https://github.com/alexm-dev/cfi) integration.
    - Supports `png`, `jpg`, `jpeg`, `webp`, `gif`, `bmp` and `ico` files up to 50mb, automatically falling back to normal previews when `cfi` is unavailable or the terminal is unsupported.
    - Added `display.preview_options.image` (`"auto"`, `"kitty"`, `"sixel"`, `"iterm2"`, `"none"`) to override or disable the image preview protocol (Windows Terminal requires `image = "sixel"`).

### Changed
- Release archives and extracted directories now include the version number (`runa-<version>-<platform>.{tar.gz,zip}`).
- **Directory cache**:
    - Increased listing cap from 30 to 100.
    - Improved caching performance by removing redundant cache rescans and per-entry path comparisons.

### Internal
- **Dependencies**:
    - Updated `jiff` to `1.2.0`
    - Updated `notify` to `9.0.1`
    - Updated `rustix` to `1.1.7`
    - Ran `cargo update`
    - Updated `codeql-action` to `4.39.7` and `actions/upload-pages-artifact` to `5.0.1`


---


## [0.16.3] - 2026-12-20

#### Preview, command runner, and cache fixes with snappier UI updates.

### Fixed
- **Directory cache**: Directory listings are now correctly removed from `DirCache`.
- **Navigation**: Saved positions/filters are now correctly evicted after hitting their capacity.
- **Previews**:
    - `bat` preview no longer loads entire files with very long lines into memory.
    - `bat` is now correctly stopped and cleaned up of any leftover processes.
- **Commands**:
    - Fixed an issue where a stuck background command process could not be closed, leaving the thread waiting.
    - Preview commands now start their own process group which is then stopped when the preview is done.

### Changed
- **Keybinds**: Removed `alternate_delete` keybind. `move_to_trash` toggle still exists.
    - _Note: Unknown/removed keybinds under `[keys]` are now ignored instead of failing to load the config_
- **Timings**:
    - Lowered preview debounce and request throttle to `15ms` for faster preview updates.
    - Lowered file info throttle to `30ms` so status bar metadata keeps up with fast navigation.

### Internal
- **Dependencies**:
    - Updated `jiff` to `1.1.1`
    - Updated `which` to `8.0.7`
    - Updated `trash` to `5.4.2`
    - Updated dev dependency `rand` to `0.10.5`
    - Ran `cargo update`
    - Updated `codeql-action` github action to `4.39.5`
    - Removed `DashMap` in favour of `Mutex` + `HashMap`


---


## [0.16.2] - 2026-12-04

#### Confirmation prompt default change and find tool rework

### Added
- **Confirmations**: Added `confirm_default_yes` under `[display]` (default `false`) to switch confirmation prompts back to `[Y/n]` so `Enter` confirms it.

### Fixed
- **Tools**: `fd/fdfind` and `bat/batcat` are now correctly detected on Debian/Ubuntu based distros.

### Changed
- **Find**: Reworked fuzzy finding into a streaming, query-driven `fd` session. Find is now much faster, takes less memory and is overall a lot more reliable in finding good results.
- **Confirmations**: Default confirmation behaviour for deletion, overwrite and trash confirmations are now set to `[y/N]`.


---


## [0.16.1] - 2026-11-29

#### Command runner output fix

### Fixed
- **Command outputs**: All non terminal commands (`terminal = false`, `output = "message"` and `output = "overlay"`) now run in their own process group on Unix, preventing them from reading terminal input from runa.

### Internal
- **Dependencies**: Ran `cargo update`.


---


## [0.16.0] - 2026-11-29

#### Customizable command output widgets, trash/recycle-bin view and more.

### Added
- **Command outputs**: Commands now can output overlays and multi-line ANSI message widgets (`output = "overlay"` or `"message"`).
- **Trash view**: Virtual trash view for cleanly navigating the trash/recycle-bin. Reachable via `g t`, `rn trash` or `"trash"` in the startup tabs. Currently only supported on Linux and Windows.
- **Shared overlays**: File information and message overlays are now shared across tabs.

### Changed
- **Error Messages**: Removed duplicated `Permission denied:` prefix from directory navigations.

### Fixed
- **Startup**: Invalid `startup.tabs` paths are now skipped instead of blocking the startup of runa.
- **Delete**: Confirmations for delete/trash dialogs now snapshot targets across reloads.
- **UI**: `go to` prefix no longer truncates.
- **Tab width**: Internal preview method now correctly renders the configured tab width to the preview pane. Preview method `bat` was not affected by this bug.
- **Tab switch**: Switching between tabs after startup no longer flashes `[Empty]`.

### Internal
- **ANSI preview parser**: Replaced `ansi-to-tui` crate with an internal parser in `utils/ansi.rs`. Avoids extra allocation and handles `Color::Reset` cleanup in previews better.
- **Dependencies**:
    - Updated `notify` to `9.0.0`.
    - Updated `trash` to `5.4.0`.
    - Added `rustix` on Unix for process-group cancellation.
- **Dev dependencies**: Removed `filetime` dev dependency in favour of `std::fs::set_times`.
- **Fedora spec**: Updated `License` tag after dependency update.
- **Refactor**:
    - Split timing constants into `throttle`, `delay` and `message` submodules.
    - Split `push_overlay_message` and `push_overlay_message_aligned` for cleaner callers who don't pass `None` for default alignment.


---


## [0.15.7] - 2026-11-20

#### File renaming fixes, switch from `chrono` to `jiff`, CI hardening and core refactors.

### Fixed
- **File renaming**:
    - Reject invalid file names (`.`, `..`, paths containing separators) to prevent accidental deletion of the current or parent directory.
    - Prevent case-only renames (`Foo.txt` -> `foo.txt`) from overwriting an existing file.

### Changed
- **Windows**: `rn.exe` now links the C runtime statically and no longer needs Visual C++ Redistributable.
- **Dependencies**: Switched from `chrono` to `jiff`.

### Internal
- **Cargo**:
    - Added `.cargo/config.toml` with `global-min-publish-age` set to 7 days. (Stable rust 1.100)
    - Ran `cargo update`.
- **Refactor**:
    - Combined `formatter.rs` and `sort.rs` into a new `listing.rs` core module.
    - Split `core/fs.rs` into `core/workers/fileop.rs` and `core/preview.rs`.
    - Renamed every duplicating module file name to a unique name.
    - Merged `core/command.rs` into `config/commands.rs`.
    - Renamed all I/O worker channels and methods after the pane and renamed `core/workers/io.rs` to `core/workers/loader.rs`.
- **CI**:
    - Pinned all actions to their specific SHA hashes.
    - `cross` install step is now verified against a pinned SHA-256 checksum.
    - `mdBook` install step is now verified against a pinned SHA-256 checksum.
    - Added 7 day dependabot cooldown for cargo checks and for GitHub action checks.
    - Replaced `dtolnay/rust-toolchain` action with the runner's preinstalled `rustup`.
    - MSRV now reads `rust-version` from `Cargo.toml`.
    - Clippy now runs with `--locked`.
    - Removed `Swatinem/rust-cache` action. CI now uses only GitHub's own actions.
    - Tests now run on all targets the CI can execute.
    - Added `Check lockfile` job to check if `Cargo.lock` matches the whole dependency graph or if its missing. Build, MSRV, Clippy and Audit wait for it.
    - Renamed `maintenance.yml` workflow to `weekly.yml`. Rust beta check also now runs with `--locked`.
    - Removed the monthly `cargo-audit` caching. CI installs it on every run now.


---


## [0.15.6] - 2026-11-10

#### Fedora spec version fix.

### Internal
- **Packaging**: The version and changelog in `runa.spec` now match the release. Packit had already set them correctly for the 0.15.5 COPR build.
- **Releases**: `packaging/RELEASES.md` now covers the `runa.spec` version bump in release preparation.


---


## [0.15.5] - 2026-11-10

#### Pane update fix and powerpc64le builds.

### Added
- **Releases**:
    - Added powerpc64le into the Packit builds for the COPR. Relevant: [#69](https://github.com/runa-fm/runa/issues/69).
    - Added powerpc64le binaries to CI/CD and GitHub releases.

### Fixed
- **Watcher Thread**: Panes are now correctly updated for directory changes.
- **Panes**: Empty directories and filters without results no longer flash on reload, for example after deleting the last file in a directory.

### Changed
- **Rust version**: Changed `rust-version` (MSRV) to `1.91`.

### Internal
- **Packaging**: Added `packaging/check-licenses.sh`, which checks that the License tag in `runa.spec` matches the licenses of the dependencies. CI runs it after every push and PR.
- **Performance**:
    - Watcher: Pending directories are allocated once, reducing allocations from 4020 to 4 for 10k events.
- **CI**:
    - Added clippy checks for each OS.
    - Dependabot now also checks GitHub actions weekly.
    - Added MSRV checks to `rust.yml`.


---


## [0.15.4] - 2026-11-09

#### Fedora package built with Fedora's Rust macros.

### Changed
- **Packaging**:
    - The Fedora package now builds with Fedora's Rust packaging macros.
    - Debug info moved into separate `runa-debuginfo` and `runa-debugsource` packages.
    - Bundled dependencies are now declared in the RPM metadata, and their licenses ship with the package.


---


## [0.15.3] - 2026-11-08

#### Fedora packaging through COPR.

### Added
- **Packaging**: runa is now available for Fedora through COPR: `sudo dnf copr enable alexm-dev/runa` and `sudo dnf install runa`.

### Internal
- **Packaging**: The AUR, Homebrew, Scoop, and Fedora packaging now live in `packaging/` in the runa repo.
_The `runa-packaging` repo is now archived as it is no longer needed._

- **Dependencies**:
    - Updated `notify` to 8.2.2.


---


## [0.15.2] - 2026-11-08

#### Pane backgrounds, entry colors in all panes and fixes.

### Added
- **Theme**:
    - `[theme] bg` sets the background of all panes. `[theme.parent]` and `[theme.preview]` `bg` override it per pane.
    - Override `[theme.entry]` per pane with `entry.fg` and `entry.bg` in `[theme.parent]` and `[theme.preview]`.

### Fixed
- **Theme**: `entry.bg` now correctly applies the background color to every entry and no longer fills the space around entries.
- **Preview**: File previews no longer cut into the pane background.
- **Tabs**: Switching to a tab for the first time no longer flashes `[Empty]`.

### Changed
- **Theme**:
    - `[theme.entry]` now applies to all panes and colors the entry name and the default file and folder icons instead of the whole row. The selection bar still wins and colors the row.
    - `[theme.parent] bg` now sets the parent pane background instead of the entry colors.
    - `[theme.parent] fg` and `[theme.preview] fg` still work as an older name for `entry.fg`.

### Internal
- **Dependencies**:
    - Updated `toml`, `unicode-width` and `trash`.
    - Ran `cargo update`.


---


## [0.15.1] - 2026-10-28

#### Fix to tabs at startup.

### Fixed
**Tabs**: Startup now loads the shown tab correctly.

### Internal
**Dependencies**: Cargo update.


---


## [0.15.0] - 2026-10-26

#### Organization migration, crate rename, performance improvements and internal cleanup.

### [**BREAKING CHANGES**]
- **runa** has moved to the `runa-fm/runa` GitHub organization. This includes the:
    - [Main repository](https://github.com/runa-fm/runa)
    - [Packaging](https://github.com/runa-fm/runa-packaging)
    - [Homebrew tap](https://github.com/runa-fm/homebrew-tap)
    - [Scoop bucket](https://github.com/runa-fm/scoop-bucket)
    - [Configuration](https://runa-fm.github.io/runa/)
- **crates.io**: The crate is now published under the new name `runa-fm`, replacing `runa-tui`.  
    _Note: runa remains a TUI file manager, this change is solely for naming consistency._

- **Migration Notice**: Users who previously added the Scoop bucket or the Homebrew tap should update their tap/bucket references to the new locations.  
    - **Homebrew**:
    ```sh
    brew uninstall runa
    brew untap alexm-dev/tap
    brew tap runa-fm/tap
    brew install runa
    ```

    - **Scoop**:
    ```sh
    scoop uninstall runa
    scoop bucket rm alexm-dev
    scoop bucket add runa-fm https://github.com/runa-fm/scoop-bucket
    scoop install runa
    ```

    - **Crates**
    ```sh
    cargo uninstall runa-tui
    cargo install runa-fm
    ```

### Internal
- **Frame**: Compute frame layouts before drawing to the UI resulting in performance improvements.
- **FileOp**: Pass `FileOp` counts to the UI instead of reading directly from the workers.
- **Runtime**: `root.rs` and `terminal.rs` are now part of the `runtime` module. `root.rs` now only holds the `RunaRoot` struct.
- **Core**: Moved `command.rs` into the `core` module.
- **App**:
    - Separated `AppContainer` from `root.rs` and moved it to its own `app/container.rs` module.
    - Moved `overlays.rs` into the `app` module.


---


## [0.14.2] - 2026-10-25

#### Directory cache and clipboard fixes, internal cleanup.

### Fixed
- **Navigation**: Revisiting a directory no longer shows an outdated listing after its content changed.
- **Clipboard**: Unmarking the lest copied entry now correctly clears the clipboard, so a paste no longer runs an empty copy.

### Changed
- **Performance**: Markers and clipboard entries are now borrowed instead of copied per frame.

### Internal
- **Workers**:
    - Each worker has its own task type instead of a shared `WorkerTask` enum. Task types live in `workers/task.rs`.
    - Directory loads now carry a `DirRequest`, which routes their response back to the pane that requested it.
- **App**:
    - `RunaRoot`, `AppContainer` and `Clipboard` live in their own modules, and all the `AppState` handlers live under `app/state/`.
    - Fields of `AppState`, `TabManager`, `RunaRoot` and `Clipboard` are all private.
- **Coding Style**: Named types for huge nested std types, one import per std module, no inline full paths unless needed.
- **CI**: Release runs only start when the repo owner triggers them.
- **Dependencies**: `cargo update`.


---


## [0.14.1] - 2026-10-23

#### Navigation, preview and config watcher fixes.

### Fixed
- **Navigation**:
    - Fast moves into or out of directories no longer leave previous or stale entries on screen.
    - Moving through a directory whose files keep changing (like build outputs) no longer jumps back or skips entries.
- **Preview**: Errors from other panes no longer replace the preview.
- **Config**:
    - Without a config folder, runa no longer watches the parent directory recursively.
    - Only the actual `runa.toml` inside the config directory triggers a reload.

### Internal
- **Workers**: Busy worker keeps newest request instead of dropping it. Errors on directory loads are routed by request and path.

> [!TIP]
> The previous version, 0.14.0, added a lot of new features.  
> Read through its [changelog](https://github.com/alexm-dev/runa/releases/tag/v0.14.0) to get up to speed,
> and see the [editor doc](https://alexm-dev.github.io/runa/config-reference/editor) and [commands doc](https://alexm-dev.github.io/runa/config-reference/commands) to set them up.


---


## [0.14.0] - 2026-10-22

#### Archive preview, custom commands, directory scrolling and more.

### Added
- **Preview**:
    - Directory previews are now scrollable.
    - Archives can preview their contents as a tree. Off by default, set it up in `[display.preview_options.archive]`.
    - Color the tree lines and mark archive content with `[theme.archive]`
- **Commands**: Bind your own commands to keys with `[commands]` (example: `lazygit = { keys = "<m-g>", cmd = "lazygit" }`)
- **Editor**:
    - Map multi-part extensions to their own command (example: `"tar.gz" = ["tar", "-xf"]`). The longest match wins, so `.tar.gz` and `.gz` can open differently.
    - Put the file anywhere in a command with `{path}`, `{name}`, `{dir}`, `{stem}` and `{unused_stem}` (example: `zip = ["7z", "x", "{path}", "-o{stem}"]` extracts `photos.zip` into `photos`).
    - `{unused_stem}` works like `{stem}` but picks `photos_1` when `photos` already exists, so nothing gets overwritten.
    - Run tools like `7z`, `tar` and more without leaving runa (example: `pdf = { cmd = ["zathura"], terminal = false }`). Failures show as a message.
    - Open files with the default app of your system (example: `system = ["pdf", "png", "html"]`). Works the same on Windows, macOS and Linux.

### Fixed
- **UI**: Last line of a file preview is now correctly drawn while in `split` border mode.
- **Config**: Full `runa.toml` writes the actual internal defaults again.
- **Docs**: Config reference matches the internal defaults and lists all key names.

### Changed
- **Editor**: Editor commands always get the absolute path of the file.

### Internal
- **Preview**: Directory previews only build their visible rows.
- **Editor**: Editor config module moved to `config/editor.rs` and the command arguments to `command.rs`.
- **Core**: File previews moved to `core/preview.rs` and metadata formatting to `core/metadata.rs`.
- **Workers**: Added the `runner` worker thread which starts editor commands in the background.
- **CI**: Documentation deployment now runs after the release workflow.
- **Clean-up**: Removed redundant tests and made module-local functions private.

> [!NOTE]
> There is no 0.13.0, this release follows 0.12.3.


---


## [0.12.3] - 2026-10-21

#### Smooth preview scrolling, preview fixes and better version output.

### Added
- **CLI**: Version output now includes the git commit hash and date when built from a git checkout.
    - Combine `-V` or `--version` with `-v/--verbose` (example: `-vV`) to also show the `rustc` version, target and build profile.

### Fixed
- **Preview**:
    - File preview no longer stays a few lines behind when scrolling.
    - Scrolling to the end of a file no longer makes the preview bounce back and forth.
    - File previews can now scroll past line 65,535.

### Changed
- **Preview**: Scrolling a file preview is now smooth and no longer jumps several lines at once.
- **CLI**: `-V` is now the flag for `--version`. `-v` alone no longer prints the version, as it is now the `--verbose` modifier.

### Internal
- **Build**: Added a `build.rs` to generate the version output with the git commit, `rustc` version and the target.
- **CI**: Pushing a release tag now runs the full release automatically:
    - First the CI, then the documentation, then the release, for the tag that was pushed.
    - Release now publishes the binaries built and tested by the CI run, instead of building them a second time.
    - Added manual dry runs that build and package the release without publishing.


---


## [0.12.2] - 2026-10-20

#### Performance improvements and fixes.

### Fixed
- **File Info**: File info now always matches the selected entry after very fast navigation.
- **Input**: Moving the input cursor over non-ASCII characters no longer crashes.
- **Sort**: The sort help widget now closes after its timeout, similar to the `go to` helper.
- **Documentation**: Fixed the `Scoop` install command in the configuration docs and in the README.

### Changed
- **Dependencies**:
    - Removed `home` crate to instead use the `std::env::home_dir` function.
    - Updated dependencies.
- **README**: runa is now marked for stable use.
- **CONTRIBUTING**: Feature requests are now linked to GitHub Discussions.

### Internal
- **Performance**: Entry names are now stored in a single allocation, improving efficiency.
- **Keymap**: Simplified prefix key handling and renamed the internal `g` prefix to `go_to`.
- **Workers**: Moved worker thread implementations to sub-modules of `core::workers`.
- **Config**:
    - Default theme style getters are now generated by a single `builtin_styles!` macro.
    - Show info options are deserialized directly, with named default formats.
    - Dialog size and position enums moved from the UI module to the config module, which also resolves their defaults.
- **Constants**:
    - Tab limit, overlay message durations, default date formats and `event_loop` poll interval are now constants.
    - Throttle times, delays and message durations are grouped in `Timings`.
- **App**: Clean-up of `event_loop` and added active `AppState` accessors.
- **CI**: `cross` version now set in one place.


---


## [0.12.1] - 2026-10-03

#### Stability fixes, plus a benchmarking suite.

### Fixed
- **Preview**: Throttled preview requests are now not dropped. Fixes the delaying of preview requests.
- **Idling**: Fixed constant redrawing after actions like clearing markers while the preview was already loaded.
- **File Entries**: Fixed a crash on file names containing certain Unicode characters whose lowercase form has a different length.
- **Tabs**: Fixed a crash when opening a new tab while the current directory could not be openend.

### Changed
- **Move file**: The "not a directory" error now shows the target path.
- **Dependencies**: Updated dependencies.

### Internal
- **Benchmarks**: Added a benchmarking suite for `time`, `report` and `disk`.
    - `report` counts allocations and memory per operation
    - `disk` uses a temporary sandbox directory to bench directory loads and previews on 10k entries.
    - `time` benches entry creation, sorting, filtering, the directory cache and previews.
- **Library crate**: Moved the code into a library target so the benchmarks can link against it. `rn` is now a wrapper around it.
- **CI**: Scheduled maintenance checks now run weekly instead of daily.


---


## [0.12.0] - 2026-07-04

#### Stability improvements and pane synchronization.

### Added
- **Watcher Thread**: Added a dedicated filesystem watcher thread to keep the panes in sync with filesystem changes.
- **UI Reloading**: Added a manual UI reload keybind (default `<c-r>`).

### Fixed
- **Preview Paths**: Fixed an issue where the preview could unreliably or wrongly load the path during preview changes.

### Changed
- **Config Watcher**: The `runa.toml` config watcher is now tied to the new watcher thread instead.
- **Message Widget**: Notification message text is now center aligned by default.
- **Cargo Update**: Updated runas dependencies


---


## [0.11.3] - 2026-05-06

#### Fixes to file actions and tabs

### Fixed
- **Stale panes**: Fixed an issue where file actions (such as `move_file`) would not correctly update the preview or parent pane.
- **Tab switch**:
    - Fixed a race condition where switching tabs would not initialize the startup tabs, causing them to be empty.
    - Fixed an issue where the status line information section could sometimes fail to render during tab switches.

### Changed
- **Cargo update**: Updated dependencies

### Internal
- **`handle_move`**: Renamed to `move_file` and moved to `handlers/file_actions`.


---


## [0.11.2] - 2026-05-04

#### Patch to documentation and configuration file.

### Fixed
- **Documentation**: Updated documentation and `runa.toml` to use the latest `theme.filename` setting
    - `rn --init-full` generated a broken `runa.toml`.

### Changed
- **Cargo update**: Updated dependencies


---


## [0.11.1] - 2026-05-03

#### Config reload, online documentation and more.

### Added
- **Config reloading**: Added automatic config reloading when `runa.toml` is modified.
- **mdBook documentation**: Published GitHub Pages-Hosted documentation covering all configurations.
    - Documentation: https://alexm-dev.github.io/runa/
    - _Note: Documentation is also included in the release archives and repository._

### Changed
- **[BREAKING] Theme.exact renamed**:
    - `[theme.exact]` has been renamed to `[theme.filename]`
- **Editor cmd**: Changed how editor filename and extension mappings resolve the target path.
    - _If you set a custom filename to a specific program/cmd, the file path will be handled in the actual directory of the file rather than in the starting directory of runa._
    - _Note: `tar -xf`, or similar, won't need special scripting to handle file paths to the actual target directory._
- **Find results**: Changed the default from `2000` to `20000`
- **Documentation**: Changed the documentation structure to not mirror the `runa_full.toml` and instead focus more on explanation of all configurable settings.
- **NavState clearing**: NavState now clears cached positions and filters after hitting a certain limit.

### Fixed
- **`preview_options`**: Fixed a typo in `preview_options` inside `runa_full.toml` and inside the documentation.
- **Startup tabs**: Fixed an issue where the tabs at startup are uninitialized before switching to them. [Issue #62](https://github.com/alexm-dev/runa/issues/62)

### Internal
- **Timings module**: Moved `timings` to the utils module.
- **Terminal module**: Moved to the `ui` module.
- **Render and panes module**: Changed how `PaneStyles` and `PaneContext` is created inside `render()`.
- **Main entry**: Adjusted main entry point to not be bloated and instead call helper functions.
- **Performance**:
    - NavState indices rebuild now calls the pre-computed `lowered()` function to not re-compute each entry name string again.
    - Preview does not build the `bat args` when the preview method is set to `internal`.


---


## [0.11.0] - 2026-04-19

#### Icon coloring, preview scrolling, performance improvements and more.

### Added
- **Preview scrolling**: Preview pane is now scrollable with the `scroll_up` and `scroll_down` keybinds. Works for both `internal` and `bat` preview methods.
- **Entry and Icon coloring**: Added coloring entries, extensions and icons.
    - It is now possible to set entry colors by the exact filename or by extension.
    ```toml
    # Set the entry color for an exact filename
    [theme.exact]
    "foo" = { fg = "#RRGGBB", bg = "#RRGGBB" }
    "bar" = { fg = "#RRGGBB", bg = "#RRGGBB" }

    # Set the entry color for extensions
    [theme.ext]
    "foo" = { fg = "#RRGGBB", bg = "#RRGGBB" }

    # Set the icon color (does not affect entry color)
    [theme.icon_color]
    foo = "#RRGGBB"
    ```

- **Editor config**: Added more editor configuration options. This introduces breaking changes. 
    - Possible to now set editors/programs for specific filenames and extensions.
    ```toml
    [editor]
    default = "nvim"
    ext = { rs = ["vim"], md = ["code"] }
    filename = { "Cargo.toml" = ["vim"] }

    # -- OR --

    [editor.ext]
    rs = ["vim"]
    md = ["code"]

    [editor.filename]
    "Cargo.toml" = ["vim"]

    # Also possible to add arguments
    ext = { md = ["code", "-d"] }
    ```

### Changed
- **[BREAKING] Editor config**: With the new editor configuration, the older `[editor] cmd = "foo"` no longer works.
    - Example:
    ```toml
    # Old 
    [editor]
    cmd = "nvim"

    # New
    [editor]
    default = "nvim"
    ```

- **Border styling**: `unified` border style now applies the separator to the outer border as well, making it look like a proper "boxed" or "unified" look.
- **Find widget**: Set `find_width` to 60 and `find_visible_results` to 8.

### Fixed
- **CLI**: Fixed an issue where the CLI arg `--init-full` generated a broken `runa.toml`. [Issue #55](https://github.com/alexm-dev/runa/issues/55)
- **Theme**: Fixed an issue where the `accent` style ignored the `separator`. Now, the separator applies the set `accent` theme and also considers the `separator` override. [Issue #56](https://github.com/alexm-dev/runa/issues/56)
- **Status line**: Fixed an issue where the `status_line.fg/bg` did not set the marker/clipboard colors correctly.
- **Selection color**: Fixed an issue where the selection color would override the marker background color when one was set.

### Internal
- **Performance improvements**:
    - Added `core/cache` module to cache shared FileEntry and sort_column data for the main pane to apply instead of re-computing all entries on each directory change, resulting in big performance improvements on navigation and directory changes.
    - Added `app/timings` module to centralize the "throttling" of worker requests, resulting in less flooding of worker activity and therefore massive efficiency improvements and smoother navigation.
    - `FileEntry` now stores the `name_str` and `ext(ension)` of an entry name to reduce re-computing of each data for each entry row.
    - `nerd_font_icons` phf-map look-ups are more efficient with the lookup happening once and without relying on lowering the entry name and extension.
    - `AppContainer` now owns `TabManager` exclusively via heap allocation.
    - `sort_column` now is a new type `StrBuffer` instead of a `Arc<[Arc<str>]>` to only do one atomic ref-count increment.
    - Removed static `META_SORT_EPOCH` and `META_SORT_CACHE` caches and instead cache the metadata of a sorted directory in a local cache resulting in memory efficiency and stability.


---


## [0.10.1] - 2026-04-06

#### Keymap overwrite bug fix and sorting performance improvements.

### Fixed
- **Key configuration**: Fixed an issue where overwriting default keybindings caused the keymap to become empty, resulting in no keybindings being set afterwards.

### Changed
- **Key-Codes**: Added support for `home`, `end`, `page_down/pgdn/pagedown` and `page_up/pgup/pageup` key-codes.

### Internal
- **Performance**: New entries and columns no longer clone the old entries while re-sorting, reducing memory during sorting.


---


## [0.10.0] - 2026-04-04

#### Sorting feature, performance improvements and more.

### Added
- **Sorting**: Added directory entry sorting. Can be triggered via the `sort = ["o"]` key-bind. 
    - Added a new sort worker thread to handle re-sorts reducing load of the initial `nav_io` worker by a lot.
    - Added multiple sorting methods: `Natural (default)`, `Name`, `Size`, `Created`, `Modified`, `Accessed`.
- **Metadata worker**: Added a new `metadata` worker task to handle all relevant `FileMetadata` calls in a `bounded(1)` thread.
    - Increases performance for the `File Info` widget as well as for the file information on the status line.
- **Cli config help** Added a new way of handling the Cli documentation helper by enabling section based key prints as well as the full documentation.
- **FileInfo Toggles**: The `[display.info]` configuration options now determine if the file metadata is computed, not just drawn to UI.  
    - When disabled, no metadata is resolved for this field, reducing memory.

### Fixed
- **Default configuration**: Fixed the `[theme.selection]` defaults being apply to the wrong color-pair. Now correctly applies to the `bg` of the selection.

### Changed
- **Default configuration**: `rn --init-full` will now generate the full documented runa configuration toml.
    - This helps reducing maintenance of adjusting each configuration file after changes.
- **Widget size**: The default widget size is now set to `small`.
- **Initial start**: Removed the initial start notification suggesting to run `rn --init` if no `runa.toml` was generated or created before.
- **FileInfo Renamed**: `FileInfo`, its `file_info.rs` module, and all its references have been to renamed to `FileMetadata` and `metadata` to accurately reflect its purpose better.
- **MetadataState**: Added a new `app/metadata.rs` sub-module to hold the file metadata handling for `AppState` synchronization.
- **Archive Attestation**: All release archives are now attested via the release workflow.

It is now possible to verify the integrity and origin of all downloaded assets:

```bash
gh attestation verify --repo alexm-dev/runa <file_name>
```

### Internal
- **Debloat**: Reworked the `config::load::default_path` and `config::load::load` functions to safe on system calls resulting in a smaller binary size.
- **Tests**:
    - Added new formatting tests to `core/formatter.rs`.
    - Added new tests to `core/metadata.rs`.
- **Performance:**
    - `FileEntry` now stores the `lowered` data of a entry name to cache it and not recompute it on every sort.
    - Added `DashMap` to `CachedMetaKey` for faster and concurrent lookups without mutex locks resulting in faster sorting.
    - Removed `CachedFileInfo` to avoid duplication of file data. Replaced with `FileMetadataCache` that caches an file metadata as `Arc<str>` for efficient lazy loading.
    - Added `selected_indices` to store the indices of a FileEntry in a vector instead of recalculating resulting in navigation changes more efficient.


---


## [0.9.1] - 2026-03-28

#### Small patch to the configuration documentation for the release archives.

### Fixed
- **Documentation**: Fixed a typo in `configuration.md` that could cause the `toml` section to be highlighted incorrectly in editors.

---


## [0.9.0] - 2026-03-28

#### Expanded the tab functionality with startup tabs, file information on the status line and more.

### Added
- **Tab Config**: Added configurable startup tabs in `runa.toml` under `[general.startup] tabs = ['/path/', '...']`.
- **CLI tab start**: Added multi-tab startup via CLI args. Example: `rn /path1/ /path2/ /path3/`.
- **Overwrite File**: Added an overwrite functionality and a confirmation widget when renaming or creating a file with the same name as an existing file.
- **Status Line Info**: Added file information to the status line, customizable via `[display.info] format = {perms} | {date} | etc..`.
- **Owner/Group Info**: Added specific Owner/Group file information for Unix.
- **Select All**: Added a keybind to select entries in a directory. Mapped by default to `select_all = ["<c-a>"]`.
- **File Dates**: Added further file information timestamps: `created` and `accessed` and added a `date_format` string configuration to set the desired date format.

### Fixed
- **Bat Preview Edge Case**: Fixed an issue that could cause the terminal session to crash when `bat` failed to fall back to the internal preview for non-regular files.
- **Rename conflict**: Fixed an issue where renaming a file does not check for case-sensitivity, resulting in errors when renaming a file. Example: `test.txt` renamed to `Test.txt`.
- **File Info Attributes**: Fixed an issue where file attributes/permissions strings were ordered incorrectly on Windows.
- **Border Style Reset**: Fixed an issue where the border style for the preview pane would reset to `square`.
- **Native Path Display**: Fixed a bug where Windows paths would inconsistently show forward slashes (`C:/`) in the UI header and tab line.
- **Bat Preview Indentation**: Fixed an issue where `PreviewMethod::Bat` (`method = bat` in the config) ignored indentation of some files.
    - Added `[display.preview] tab_width = 4` to set the indentation width for `bat`. This provides a fallback for files with no defined indentation.

### Changed
- **Tab Cycle**: Removed the redundant `tab_cycle` keybind, since its basically the same as `tab_next`.
- **Editor Configuration**: Changed how `runa` resolves the editor configured in `runa.toml`. It is now possible to use `code` on Windows instead of `code.cmd` for Visual Studio Code although both work.
- **Tab Line**: The home directory is now shortened to `~` in the tab line.
- **[BREAKING] FileInfo Widget**: Moved customization of the FileInfo widget to `[theme.widget]`.
    - **Note**: `[theme.info]` now specifically holds the `ColorPair` (fg, bg) for status line info tags.
    - **Action Required**: If you have a custom theme, move your previous `[theme.info]` widget settings to `[theme.widget]` to maintain your UI appearance.

### Internal
- **Dependency Update**: Updated dependencies via `cargo update`
- **AppState handlers**: Moved all handlers into sub-modules. (file_actions, nav_actions, input_mode and overlay_handlers).
- **FileInfo module**: Moved all `FileInfo` related functions and structs to a new core module: `core/file_info.rs`.


---


## [0.8.0] - 2026-02-22

#### Tabs added to `runa`. Better workflow and easier directory overview with up to 9 tabs.

### Added:
- **Tabs**: Added the ability to add tabs and manage a multi-tab workflow.
- **Tab Status Bar**: Customizable status bar via `tab.line_format`.
- **Widget Scrolling**: Added widget scrolling to the **delete**, **move action**, and **key-bind help** widgets.
- **Linux musl binaries**: Added Linux binaries for musl.

### Breaking Changes:
- Due to the new scroll feature for widgets, there has been a change in the default key bindings for runa.
- `alternate_delete` is now by default mapped to `<m-d>` or `alt+d`.
- `clear_clipboard` is now by default mapped to `<f2>`.

### Changed:
- **`Clipboard`**: To enable cross-tab clipboard support, moved clipboard from `ActionContext` into the new central `RunaRoot` struct.
- **`Workers`**: Refactored worker ownership from `AppState` into the central `RunaRoot` struct.

### Fixed
- **Nav IO worker**: Fixed issues caused by unbounded channel by switching to bounded(1).
- **Border Shapes**: Fixed an issue where the border shape would reset to `"squared"` on root and on previews.

### Internal:
- **RunaRoot**: Added a central struct which holds `Clipboard`, `AppContainer` and `Workers`. Due to tabs being added, these data structures needed to be managed out of AppState.
- **AppContainer**: Added a internal container struct to manage and hold the new `TabManager` for tabs mode and a boxed `AppState` for single (no-tab) mode.
- **CI**: Improved CI workflow to check more build variants and include additional checks like `clippy`, `fmt` and `audit`.
- **CI**: Added `cross` to the CI and release workflows for Linux targets.
- **Performance**: Cached `entry.path` in `core::fm::browse_dir` to remove redundant calls whenever a directory has symlinks.


---


## [0.7.0] - 2026-02-06

#### Major responsiveness and UX improvements, including a redesigned worker thread model, smarter preview/parent handling, expanded keybinding support, and new UI widgets.

### Added:
- **Worker threads**: `runa` runs on a 6 (+1 UI thread) worker thread engine now for better responsiveness. Added `preview_io` and `parent_io` worker thread by splitting up the original `io_worker`.
- **Keybind help**: A new overlay widget to showcase all the mapped keybindings defined in `runa.toml`. Triggered by `?`.
- **`go_to_bottom`**: Added a new quick keybind to go to the last entry of a directory. Mapped to `shift+g` (`G`) by default.
- **WidgetTheme**: Added `[WidgetTheme].label` and `.value` coloring for section values of widgets. (**Label**: `Name`, `Size`; **Value**: `runa.toml`, `10KB`)
- Wider keybind support: Added a much wider support for different ways of defining keybinds. Example: `"<c-d>"`, `"Ctrl+d"`, `ctrl+d`, `<space>`, etc.
- **Status line**: Added a better informative status line (Header and or Footer) to display `task` counts that are running, `clipboard` count, `marker` count, `filter` and `entry_count`. Each section can be set to `header` or `footer`.
- **Clear clipboard**: Added a new keybind to clear all the current copied entries (by default `<c-u>`).
- **Clear all**: Added a new keybind to clear all (the markers, the filter, the clipboard) (by default `<c-l>`).

### Breaking Changes
- Due to `[display.status]` now also storing the `entry_count` value, you will need to move the old `entry_count` into `[display.status]`:
- Before:


    ```toml
    [display]
    entry_count = "footer"
    ```

- Now:

    ```toml
    [display.status]
    entry_count = "footer"
    ```

### Fixed:
- **Stale preview content**: Fixed edge-case that incorrectly updates preview content in bigger directories.
- **Stale parent pane**: Fixed incorrectly update of parent pane content in very fast directory switching.
- **Auto-Complete**: Now correctly auto-completes the correct written path instead of the first entry with the written entry.

### Changed:
- **Worker**: Set `parent_io`, `preview_io` and `preview_file` to `bounded(1)` worker channel and removed coalescing in the `start_io_worker` and in `start_preview`.
- **`AppState::tick()`**: Refactored `DirectoryLoaded` worker response handling to use independent condition checks instead of an else-if chain, allowing nav, preview and parent updates to be evaluated separately.
- **Prefix key**: Possible to close prefix menu with `esc` now.
- **Config macros**: Added getter macro to `config/input` and reworked `override_if_changed` (now `override_themes`)

### Internal:
- **Performance**:  
    - Caching of preview lines in `app/preview.rs` instead of redrawing preview lines on every single preview change.
    - Made `always_show` in `core/formatter` being optional to not use the hashset when `always_show` is empty.
    - Added a `should_request` check in `request_parent_content` to check if entries of a path is already cached in `ParentState` instead of sending a new worker request everytime.
- **Tests**: Added new `core/worker` and `core/formatter` tests.
- **Cargo update**: Updated all runa dependencies to latest versions.


---


## [0.6.2] - 2026-02-02

### Patch to input mode

### Fixed
- **Input mode**: New `g` prefix keybind now correctly ignores normal input when typing.


---


## [0.6.1] - 2026-02-01

### Patch to keymap

### Fixed
- Keymap: Prefix actions (e.g., `g` + `h` for "Go to home") no longer overwrite or conflict with single-key actions (`h`, `p`, etc.) after removing their insertion into the main keymap. Now you can use the same keys both for navigation and for prefix commands.


---


## [0.6.0] - 2026-02-01

### New overlay and keybindings for easier navigation of directories and entries.

### Added
- **`g` prefix navigation:** Implemented the `"g"` prefix to quickly jump to the first selection (`go_to_top`), to the home (`go_to_home`) or a specific path (`go_to_path`).
- **`go_to_path` function:** Added the ability to jump to a specific path using `fd`-powered auto-complete.
- **Go To Help overlay:** Introduced a smart overlay widget that visualizes available `"g"` prefix navigation options.
- **Configurable `go_to` bindings:** `go_to_top`, `go_to_path`, `go_to_home` actions in `[keys]` config; these are triggered by the `"g"` prefix.
- **Cycling directory autocomplete:** Added stateful, cycling directory autocomplete with Tab in path entry prompts, allowing to cycle and select directory completions from the current input.

### Fixed
- **Empty parent content**: Fixed parent pane being blank when starting runa in a empty directory.
- **Display layout**: Fixed `[display.layout]` being forced to always include all the layout options keys.
- **Broken previews**: Fixed edge case where previews of library/object files (`.a`) could cause the UI to break.

### Changed
- **AUR PKGBUILD**: Moved the PKGBUILD and the aur.yml action workflow into a dedicated [runa-packaging](https://github.com/alexm-dev/runa-packaging).
- **Keymap refactor:** Separated binding helpers and `parse_key` for improved maintainability and clarity.


---


### [0.5.13] - 2026-01-30

Small packaging update.

### Added
- Release assets: Added Windows ARM64 (aarch64) binary to release archives.
- CLI help: Added `--version, -v` to cli `--help` message.

### Changed
- Artifact structure and release workflow: Release archives now always include a top-level folder. Assets include full documentation and license files.
- Release process: All release tags from this version onward are signed
- Branding: Updated terminology to describe `runa` as a `file manager` rather than a `file browser` (no functional changes).


---


## [0.5.12] - 2026-01-29

### Added
- `exe_color`: Added executable coloring to Windows.

### Fixed
- File preview: Correctly update file previews after opening or editing a file and closing the editor.
- `fd` and `bat` checks: Fixed cached checks for `bat` and `fd` to now correctly apply the actually found binary instead of re-checking.
- Preview selection: Selection highlight now synchronizes exactly with directory/file preview changes.

### Changed
- `instant_preview`: Now set to true by default.
- Preview debounce: Reduced debounce interval from 75ms to 50ms for a snappier preview.

### Internal
- Preview directory: Removed legacy directory preview function that was never used by internal preview since the worker threads update.


---


## [0.5.11] - 2026-01-25

Patch and fixes to copy logic.

### Added
- Icons: Added more nerd font icon variants to special folders and files.

### Fixed
- Copy: Hardened copy logic to correctly check paths before attempting a copy action
- Folders: No longer create a destination folder if the copy/move action fails due to a permission error or other failure. This prevents creation of empty or partially-created directories on failed actions.
- Move: Input of move action now accepts `~` as a valid path to the home directory.

### Changed
- Icons: Changed the default file nerd font icon from `\uf0f6` to `\uf15b`
- Initial CLI: Changed initial CLI message after running runa for the first time and no `runa.toml` exists.


---

## [0.5.8], [0.5.9], [0.5.10] - void

**Skipped releases:**  
Versions `v0.5.8`, `v0.5.9`, and `v0.5.10` were not published due to release process issues related to enabling immutable releases on GitHub.
No assets or release notes exist for these versions.

All planned changes and fixes from 0.5.8 are included in `v0.5.11`.

---


## [0.5.7] - 2026-01-24

Improved symlink support, improvements to theming and performance optimizations.  
**Note:** Some settings in your `runa.toml` config **must now be placed under a `[general]` section** (see Breaking Changes).

### Added
- `show_symlink`: Symlinks can be toggled now.
- Symlink coloring: Added coloring for symlinks beyond just the symlink target coloring.
- `exe_color`: Added coloring for executables/binaries on unix.
- `entry_count`: Count of the entries in the current directory. Choose between: `"footer"`, `"header"` or `"none"`, to choose where to show the entry count or to disable it.
- Symlink tracking: Added symlink logic to indicate if links are broken or not.

### Breaking Changes
- `[general]` section in runa.toml: Wrapped the general settings like `dirs_first`, `show_hidden`, etc., to `[general]`.  
If runa feels "reset" after the update, ensure your settings are under the new `[general]` header..
- Before:

    ```toml
    dirs_first = true
    show_hidden = true
    move_to_trash = true
    ```
- Now:

    ```toml
    [general]
    dirs_first = true
    show_hidden = true
    move_to_trash = true
    ```


### Changed
- Symlink sorting: Symlinks now are correctly sorted.
- `bat` preview method: Made `wrap = false` to default.
- `MAX_PREVIEW_SIZE`: Set the maximum file size for previews to 5gb.  
Note: Internal preview reads only pane-visible lines, so RAM usage remains minimal regardless of file size. The limit is a precaution against processing excessively large files.

### Internal
- Performance: `filter_entries` optimized to instead check ASCII stack buffer AND fallback to unicode if file entries are non ascii.
- Performance: `display_path` is now cached in `NavState` to not create a new path string everytime.
- Performance: Removed `readable_path` to instead use `clean_display_path` for a optimized path string.
- Performance: Cache symlink status in FileEntry to avoid recalculating symlink flags during UI rendering.


---


## [0.5.6] - 2026-01-21

Performance improvements and polish.  
Overall improvement of error handling.

### Added
- `alternate_delete`: Keybind to switch between moving files to trash and permanently deleting files. [(#29)](https://github.com/alexm-dev/runa/pull/29)

### Fixed
- No filter result flicker: Fixed a flicker showing `[No results for this filter]` when navigating in and out of a filtered dir. [(1ab1b05)](https://github.com/alexm-dev/runa/commit/1ab1b05a590ea2cc2231470a0d2836fc7365cf10)
- Unfiltered content flash: Fixed a very subtle stale content update when moving **out** of a filtered dir. [(7ce0469)](https://github.com/alexm-dev/runa/commit/7ce0469d56bea0e2db4482f9128d2820c8af01e5)
- Filter selection: Fixed filter removing the selection index after moving out of a filtered entry. [(3d82a31)](https://github.com/alexm-dev/runa/commit/3d82a31566417d7c6da3f251bf606d7d3a630424)

### Changed
- Visibility refactor: Set function visibility to crate only. [(#29)](https://github.com/alexm-dev/runa/pull/29)
- `fd` check: Hardened how runa checks for `fd` and handles errors if not available. [(ea7d9cb)](https://github.com/alexm-dev/runa/commit/ea7d9cb2f074519eac6271f5ebe5a0725d84f014)
- `FileOperation::Copy`: Improved copy error handling. [(ac0e7ed)](https://github.com/alexm-dev/runa/commit/ac0e7ede08cb38b71102f3f8eb7920085f4552ec)
- `open_in_editor`: Hardened open in editor logic to catch false argument errors. [(#29)](https://github.com/alexm-dev/runa/pull/29)
- `handle_go_into_dir`: Hardened handler to catch recursive loop errors via circular links. [(15a258c)](https://github.com/alexm-dev/runa/commit/15a258c5a5ca749c8cf37010efa88b1c824458f0)
- `handle_move`: Hardened move handler to catch potential moving of parent dir into subdir logic error. [(0292897)](https://github.com/alexm-dev/runa/commit/02928972ab824f44c2427b542409cddd267bee6e)

### Internal
- Performance: Improved performance of `preview_with_bat`. [(ea7d9cb)](https://github.com/alexm-dev/runa/commit/ea7d9cb2f074519eac6271f5ebe5a0725d84f014)
- Performance: Removed lowercase_name field from FileEntry resulting in less allocations. [(7c591f9)](https://github.com/alexm-dev/runa/commit/7c591f9dac9feb368367d3e3cb0827719b4d8c15)
- Performance: Changed `sort_entries` to by sort_by_chached_key instead of simple sort_by. [(0d1a8c9)](https://github.com/alexm-dev/runa/commit/0d1a8c9c58db438fee2cda4530721affa108b4bf)
- Performance: Optimized `render_root_and_header` by reducing string allocations. [(fea03f3)](https://github.com/alexm-dev/runa/commit/fea03f3337b7e698f7446e9d1051af009d8f45c9)
- Performance: Optimized `ui/icons` lowercase string checks. [(0d1a8c9)](https://github.com/alexm-dev/runa/commit/0d1a8c9c58db438fee2cda4530721affa108b4bf)
- Performance: Optimized worker threads by removing redundant string conversions during message handling.
- Inline attributes: Added inline attributes to getter functions. [(#29)](https://github.com/alexm-dev/runa/pull/29)
- Tests: Added core/fm and app/state integration tests. [(#29)](https://github.com/alexm-dev/runa/pull/29)

---


## [0.5.5] - 2026-01-19

Quick patch to fix Cargo.toml issue

### Fixed
- Cargo.toml: removed invalid `documentation` field to fix publish issues.
- Pinned exact versions of dependencies to ensure reproducible builds:
  - `crossbeam-channel = "0.5.15"`
  - `chrono = "0.4.43"`

---


## [0.5.4] - 2026-01-19

### Added
- Move function: New move function, by default mapped to `m`, moves files to a directory via input. [(#25)](https://github.com/alexm-dev/runa/pull/25)
- Move widget auto-complete: New move function input has auto-complete, to make it easier to find paths to move into. [(#25)](https://github.com/alexm-dev/runa/pull/25)
- Dialog separators: Added horizontal separators to Delete, Move and Find widgets/dialogs, to visually separate input from the rest of the widget.
- Move to trash: Toggle to enable files to be moved to trash instead of permanent deletion.
- CLI path start: Added a way to start `runa` at a different path via CLI args.

### Fixed
- Preview width truncation: Now correctly requests a initial preview based on the actual pane width of the preview pane

### Changed
- Layout metrics debounce for preview: Added a debounce for layout metrics changes, resulting in fewer preview requests for changing the terminal size.
- Navigation hardening: Navigation is now hardened to correctly stop navigation when a directory is permission denied.
- Integration tests: Moved integration tests to their specific modules instead of a central `tests/` directory.


---


## [0.5.3] - 2026-01-17

Quick fix for selection entry flicker and `"[Empty]"` flicker on terminals like Windows Terminal.

### Fixed
- **Selection flicker**: The set_path function no longer resets the selection index to 0 or clears the entries prematurely.  
This eliminates rapid flickering of the selection highlight and the `[Empty]` label when navigating directories, especially on Windows terminals.


---


## [0.5.2] - 2026-01-16

File entry performance improvements. `runa` should now feel much smoother in larger directories.

### Added
- **New Theme presets**: Added more theme presets. [(#23)](https://github.com/alexm-dev/runa/pull/23)
- **Selection mode**: Added a new toggle to disable or enable the selection coloring modes for the parent and or the preview pane [(#24)](https://github.com/alexm-dev/runa/pull/24)

### Changed
- **FileEntry refactor**: Refactored FileEntry and `core/fm` for substantial performance improvements [(#21)](https://github.com/alexm-dev/runa/pull/21)
- **UI module refactor**: Improved UI modules for better maintainability [(#20)](https://github.com/alexm-dev/runa/pull/20)
- **Theming**: Changed how parent and preview panes now use selection and entry theme fields in ui/render as overrides instead [(#20)](https://github.com/alexm-dev/runa/pull/20)

### Internal
- `runa` is now using dual-license with `MIT` OR `Apache-2.0`


---


## [0.5.1] - 2026-01-11

### Added
- **bat integration**: Added `bat` as an preview option to the internal preview. Can be set in `runa.toml` under `[display.preview_options]`
- **Clear Markers/Filters**: Added a `clear_filters` and `clear_markers` keybind option to clear either.
- **Icons**: Added optional nerd font icons. Is desabled by default.
- **Dynamic find widget**: Made the find widget more customizable by adding a `find_visible_results` option.

### Fixed
- **Parent pane**: Fixed the parent pane stale content update **and** optimized the parent directory selection being reset and redrawn after every directory change.
- **Directory Marker**: Fixed the `dir_marker` option to toggle the `/` for all panes.
- **Internal defaults**: All theme options now correctly respect the internal defaults. Writing `"default"` now correctly applies internal default.

### Breaking Changes
- **Dialog Size Configuration (`DialogSize::Custom`) now uses cells, not percentages:**
  - All custom dialog size values specified as arrays (e.g. `size = [70, 20]`) are now interpreted as exact cell (column/row) counts instead of percentages.
  - **Before:** `size = [70, 20]` meant 70% width and 20% height of the terminal area.
  - **Now:** `size = [70, 20]` means 70 columns wide and 20 rows tall.
  - Presets like `size = "small"` remain percentage-based.
  - **If you had custom dialog sizes or positions configured previously, please review your `runa.toml` and update values for your preferred appearance.**

### Changed
- **fd exclusions**: Switched to using a central exclusion map for `fd` searches. Added multiple default directories (e.g., `.git`, `node_modules`, `target`, `venv`, etc.) to reduce noise and improve relevance when searching. This also makes it easier to maintain and update the exclusion list.

### Internal
- **Core refactor**: Moved `formatter.rs` from utils/ to core/, since formatter now handles all core formatting logic of multiple functions.
- **Renamed file_manager.rs**: `file_manager.rs` is renamed to `rm.rs` to keep it more simple :)
- **Renamed find**: `find.rs` is renamed to `proc.rs` since it now handles all subprocesses spawned by runa.


---


## [0.5.0] - 2026-01-08

UI related additions and more.

### Added
- **Marker coloring**: Added a new `clipboard` config option to color the yanked and selected entries with a different marker color. Now its easier to indicate which entry was yanked.
- **Pane markers**: Added markers to panes. Now persistent markers will be shown/rendered in each preview and parent pane.
- **Toggle Marker jump**: Added `toggle_marker_jump` configuration option to theme.display to toggle if multiselect should jump to the first entry when the selection is at the last entry.
- **Instant Preview**: Added `instant_preview` configuration option to toggle between instant preview (requesting previews on every selection change) and pending previews. Off by default.
- **Empty filter**: Added a `No results for this filter` message when a filter applied shows no entries.

### Breaking Changes
- The keys `selection_fg` / `selection_bg` from `[theme.preview]` / `[theme.parent]` are now replaced by `selection.fg` / `selection.bg` or `[theme.preview.selection]` / `[theme.parent.selection]`
    - **New keys**:
    ```toml
    [theme.preview]
    fg = "default"
    bg = "default"
    selection.fg = "default"
    selection.bg = "default"

    ## Sub tables:

    [theme.preview.selection]
    fg = "default"
    bg = "default"
    ```
- If you set the selection colors for each pane, then these changes are breaking changes for you config.

### Fixed
- **Directory copy**: Fixed directories being unable to be copied.
- **Filter preview update**: Fixed preview data not being cleared when a filter shows no entries.
- **Config defaults:** `RawConfig` now explicitly sets default values for all fields, ensuring core options like `dirs_first` and `show_hidden` are enabled when configuration is omitted.

### Internal
- **Find**: Optimization for the find feature. Now lists the results faster.
- **Cargo update**: Dependencies updated to patch crates.
- **Worker thread API**: Worker thread spawnm functions are now private functions since worker threads are now spawned through `Workers` struct.
- **Preview constants**: Moved preview byte size and line count checks to the top of `core/workers.rs` for better clarity and maintainability.


---


## [0.4.0] - 2026-01-06

New feature update: The fuzzy finder.

### Added
- **Find function**: Added a new (fuzzy) find function to quickly search your directories and files.
    - Note: This feature optionally leverages the external tool [fd](https://github.com/sharkdp/fd) for high-performance recursive traversal.
- **Scrollable find results**: Added a scroll able find result list to the new find function to scroll through the results in the widget.
- **Persistent filters**: Made filters persist for each directory it is applied to.
- **Configurable maximum find results**: Added a new configuration to change the internal defaults for the new find function. (Internal default is 2000).
- **Internal themes**: Added internal themes which can be set in the `runa.toml` config.

### Fixed
- **Parent pane**: Fixed a stale parent content request after initial startup of runa.
- **Pane Requests**: Improved ID handling for pane requests, making request IDs more robust and reliable.

### Internal
- **Code file structure**: Refactored modules and sub-modules for better maintainability. In example: Moved **core** runa modules, like `file_manager`, `worker`, etc. into `core`.
- **Worker thread separation**: Separated worker threads to individual lines for better performance. FileOp, Nav, Find and IO have each their own worker now.
- **External binary detection**: Integrated which for graceful detection of the fd search backend, providing user notifications if the tool is missing.
- **Tests**: Added new `find` related tests.

---


## [0.3.10] - 2025-12-30

Quick configuration generation patch when `runa.toml` is generated with `rn --init-full`

### Fixed
- **Initial configuration**: Fixed full `runa.toml` initial config generation made by cli arg `rn --init-full`. Now generates the correct configuration and honors the internal defaults.


---


## [0.3.9] - 2025-12-30

### Added
- **Path string**: Display `~` for the home directory at the top of the TUI instead of the full absolute path.

### Changed
- **Internal default colors**: Changed internal default colors of `border`, `selection`, `titles` and `directory`.
**show_hidden**: Enabled `show_hidden` by default and is set to enabled internally.
- **Parent Pane**: Removed root indicator `/` in the parent pane, since `path_str` handles that in `ui.rs`.


---


### Changed

## [0.3.8] - 2025-12-30

Quick integration test patch for a more robust testing of runa with `cargo test`.

### Internal
**Testing**: Improved error handling and sandboxing of `nav_tests`, `utils_tests`, `worker_tests`, and `ui_tests`


---


## [0.3.7] - 2025-12-30

Quick patch to fix the cli message to show the correct cli args.

### Fixed
- **CLI message**: Fixed cli initial message to correctly show the cli args. `--init-minimal` to `--init-full`
- **Formatter** Fixed `formatter.rs` warning showing unused import for unix in `format_attributes`.

### Changed
- **Widget Size Default**: Adjusted the default for dialog widgets to DialogSize::Small.


---


## [0.3.6] - 2025-12-30

### Added
- **Overlay widgets**: Added support for overlay widgets to dynamically toggle between widgets. Implemented the ShowInfo overlay as the first one.
- **ShowInfo**: Implemented the new showinfo overlay for file information.
- **Toggle Marker Advance**: Improved marker toggle logic. Now jumps to the next entry to make marking more seamless and easier.
- **Border shape**: Added border shapes to configuration. "square", "rounded" or "double".
- **Status line configuration**: Added status line configuration options.

### Changed
- Refactored dialog position logic for all widgets: Dialogs that use `TopLeft`, `TopRight`, or `Custom()` now appear a few rows lower in unified border mode so they never cover status or title lines

### Fixed
- **Input fields**: Input widgets now dynamically crop/scroll horizontally and keep the widget size during terminal resize.

### Internal
- **Theme/Config Consistency**: Dialog style, position, and size are now fully driven from theme/configuration.
- New `dialog_position_unified` and `adjusted_dialog_position` helpers to help with the widget drawing modes for each border mode.
- **Dependencies**: Added `humansize` and `chrono` crates for ShowInfo overlay widget.


---


## [0.3.5] - 2025-12-28

### Fixed
- **Preview Pane**: Resolved a race condition that caused a brief flash of old directory entries when rapidly navigating between folders immediately after startup.

### Internal
- **Allocation Optimization**: Optimized `tick()` in `app.rs` to pre-calculate the selected path, reducing the times `PathBuf` and string joins are done during the tick loop.


---


## [0.3.4] - 2025-12-28

### Added
- **Input polish**: Added cursor movement within input fields.
- **File collision**: Added `get_unused_path` to utils.rs. It now becomes `test_1.txt` instead of colliding.

### Fixed
- **Nav persistence**: The cursor now follows the file name when filtering. No more jumping back to the top when you type.

### Internal
- **Hardened NavState**: Threw 1 million iterations at the navigation math. It’s rock solid now.
- **Refactoring**: Renamed `popup` to `dialog` across codebase for better naming. (Just feels better).
- **Testing**: Added a bunch more of unit tests.
- **Documentation**: Added some documentation of code and modules. Still working on more...

---


## [0.3.3] - 2025-12-26

### Internal
- **Dependency update**: Updated `unicode-width` from `0.2.0` to `0.2.2`


---


## [0.3.2] - 2025-12-26

### Internal
- **Terminal backend update**: Updated `ratatui` from `0.29.0` to `0.30.0`


---


## [0.3.1] - 2025-12-26

### Changed
- **README image scaling**: Fixed image sizing so screenshots render correctly for github and crates.io


---


## [0.3.0] - 2025-12-26

The first release under the name of `runa` :D
This is a big one.
`runa` is now officialy a file browser. v0.3.0 is still the beginning, there will be more good things to come...

### Added
- **File actions**: Create files, create directories, copy (yank) and paste files/directories, delete files/directories, rename files/directories
- **Filtering**: Filter through the current directory to only select what you need.
- **Customizable widgets**: Customize all the popup widgets, Customize the Multiselect marker, Customize the positions of the widgets, Customize the coloring of the widgets.
- **Multiselect**: Select and act on multiple files at once.
- **Customizable keybindings for file actions**: Improved keymapping to enable modifiers for all actions.
- **Status line**: See the applied filter, see the amount of files being yanked/copied
- **New [theme.widgets] config section.** for widget styling. Customize the entire positions and size if you desire.

### Fixed
- **Path info**: Path info is now using correct padding.

### Internal
- **Tons of refactors**: Added new modoules: app/actions, app/handlers to help seperate AppState logic.
- **Keymapping**: Removed keycode_to_str for usage of Keymap struct, that maps all the keys correctly and more efficient.
- **Widget deserialization**: Implemented a custom deserialization method for widgets to ease config verbosity.

And much more...

I wish you all a Merry Christmas!


---


## [0.2.14] - 2025-12-23

### Changed
- Finalized the change from **runner** to **runa**
- All project references now use **runa**, **runa-tui** and the binary **rn**

---

## [0.2.13] - 2025-12-23

## Changed
- Renamed the project from **runner** to **runa**
- Crate is now published as **runa-tui** (previously `runner-tui`)
- Deprecated the `runner-tui` crate on crates.io; please use `runa-tui` for new installations

---

## [0.2.12] - 2025-12-23
### Added
- **Empty Directories indicator**: Now shows `[Empty]` when a directory is empty, in the main and preview pane.

### Fixed
- **Entry coloring**: Fixed/Added a entry coloring fallback to `[theme.entry]` instead of internal default.


## [v0.2.11] - 2025-12-22

### Changed
- **Default config**: Changed the `--init` config to generate a default `runa signature` theme instead of internal defaults. Note: This is the first of many themes.

### Fixed
- **UI Stability**: Hardened the padding logic with a match guard to prevent invalid or negative spacing values.


## [v0.2.10] - 2025-12-22

### Fixed
- Selection background and foreground colors for each pane now renders correctly.
- Fixed a bug where the underline background in `[theme.underline]` would falsely overide the selection background even if false. Now correctly respects the `preview_underline_color` toggle.

### Added
- **Theme Overides**: Implemented a Global-to-Local overide system, where panes can inherit global selection styles from `[theme.selection]` or define their own.
- **Entry Padding**: Added `entry_padding` configuration to allow customization of padding between entries and the pane edge.
- **Navigation Wrapping**: Navigating past the last entry now wraps back to the top.
- **Expaned Theme Support**: Can now use 3 digit HEX colors as well.

### Changed
- **Parent pane**: Renamed the former `Origin` pane to `Parent` pane
- **Display layout**: Changed how the configuration holds the pane / ratio layouts. Now inside `[display.layout]`!
- **Defaults**: Changed the defaults of `Parent` (former `Origin`) to be enabled by default. Also the init config now comments out all the defaults except some few
- **Clean configuration init**: The `--init` command now generates a cleaner `runa.toml` by commentig out most internal defaults.

### Internal
- Optimized "Global-to-Local" theme engine to correctly resolve color overides and inheritance, improving runtime overhead.



---




## [v0.2.9] - 2025-12-22

### Fixed
- Fixed being unable to open a directory with a selected editor from the runa.toml config


---



## [v0.2.8] - 2025-12-22
## Changed
- Updated Cargo release profiles in `Cargo.toml` for optimized builds.



---


## [v0.2.7] - 2025-12-22
## Added
- **Preview underline theming**: Added `[theme.underline]` section to customize underline colors.
- **Preview color source toggle**: New `preview_underline_color` setting to choose between `[theme.underline]` or the standard `[theme.selection]` colors for the underline.

## Changed
- **Preview underline default**: Enabled preview underline to be enabled by default in the runa.toml.

## Internal
- **UI refactor**: Cleaned up the render function in ui.rs to improve readability and context.


---


## [v0.2.6] - 2025-12-22
### Fixed
- **File/Directory preview**: Fixed issue where preview did not correctly render when pane sizes where inconsistent. Now using `unicode-width` to correctly calculate pane width.
- **Pane ratios**: Pane ratios are now correctly calculated and will always internally calculate to 100%, meaning its not needed to always have 100% ratio in the runa.toml config.

### Added
- **Preview underline**: Toggle to enable a underline for the preview pane.
- **Directory colors**: Colors for directories are now independent of entry colors.

### Internal
- **Massive refactor**:  
    - Refactored `AppState` with modular app sub-modules: `app/nav.rs`, `app/parent.rs` and `app/preview.rs`
    - Refactored `Config` to make it more maintainable `config/themes`, `config/display`, `config/input`.
    - Separated UI functions from `terminal.rs` and added UI specific modules: `ui.rs`, `ui/panes.rs`, `ui/widgets.rs`
    - `worker.rs`: Ensured preview lines properly account for Unicode width and ignore control characters and tabs, preserving visual alignment in the TUI.
    - All worker responses and previews now produce strings of the exact pane_width, so TUI rendering remains stable regardless of file names or content length.

- **Tests**: Added formatting and worker tests

---

## [v0.2.5] - 2025-12-21
### Fixed
- **File Preview:** Fixed an issue where files without extensions and with very short names (≤ 3 characters, for example `ht`, `xy`) were incorrectly shown in the preview pane.
- **Preview Bleed/Race:** Hardened preview logic to ensure only the freshest preview request result is ever shown, preventing bleed from stale async worker responses during very fast navigation.

### Changed
- Reduced the default maximum number of previewed lines from 60 to 50 for better fit across a variety of terminal sizes. (Will make it configurable in following releases)
- Increased tick debounce from 15 to 75 milliseconds to reduce excessive preview requests during very fast navigation.

### Internal
- Improved worker-response by relying on request IDs to always honor the latest directory or preview pane update, eliminating edge cases with rapid async requests.
- Clarified and strengthened file preview and worker-response logic, including improved state handling and fewer UI edge case bugs.

---

## [v0.2.4] - 2025-12-20
### Changed
- Switched `always_show` config to use `HashSet<OsString>` for much faster and efficient lookups.
- Set default value of `always_show` to empty for a saner default config.

### Internal
- Refactored config module for better maintainability: introduced `RawConfig` for deserialization, and `Config` for runtime usage.

---

## What's New in v0.2.1 and v0.2.2

## UI improvements

- Improved pane customization by adding pane specific selection cache.
- Custom Path Styling (v0.2.2): Addded a dedicated theme.path configuration to customize the path at the top of the UI.
- Pane-Specific Selections (v0.2.2): Added selection foreground and background colors for each pane for more customization.

## Performance

- Switched to crossbeam-channel for better thread sync.
- Performance improvements by reducing event_loop string creation.
- Optimized always_show and other flags by using Atomics.
- Migrated text rendering to use Line and Span for better performance and future-proofing.

## Fixes
- Fixed preview sorting issue. Now shows the directories in the correct oder.
