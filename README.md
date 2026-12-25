# SHIELD-Intelligence Cleaner

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Shell: Bash](https://img.shields.io/badge/Shell-Bash-green.svg)](https://www.gnu.org/software/bash/)
[![Platform: Arch Linux](https://img.shields.io/badge/Platform-Arch%20Linux-1793D1.svg)](https://archlinux.org/)
[![AUR version](https://img.shields.io/aur/version/shield-cleaner.svg)](https://aur.archlinux.org/packages/shield-cleaner)

Advanced, safety-first system maintenance tool for Arch Linux with interactive and automated cleaning capabilities.

**By [SHIELD Intelligence](https://shieldintelligence.in)** — official website: **https://shieldintelligence.in**

## Features

- 🛡 **Safe by default**: `--all` runs only the conservative system set — no trash, developer caches, application caches, Flatpak or Snap unless you select them explicitly
- 🔍 **Real dry-run**: `--dry-run` previews every operation and *never* modifies anything, including via `sudo`
- 🎯 **Modular modules**: pacman, yay, journal, thumbnails, temp, trash, npm, pnpm, bun, gradle, discord, browser-cache, flatpak, snap
- 📊 **Honest reporting**: detected targets with sizes before execution, then success / skipped / failed listed separately with *measured* (before/after, never negative) space reclaimed
- ⏭ **Running apps are respected**: Discord and Chrome/Chromium caches are skipped while the app is running — applications are never killed
- 🎨 **Color-coded output**: SHIELD Intelligence-branded terminal output (disabled automatically when piped, and with `NO_COLOR`)

## Quick Start

```bash
# Install via yay
yay -S shield-cleaner

# Run in interactive mode (prompts for each action)
shield-cleaner

# Preview the safe default maintenance (dry-run, changes nothing)
shield-cleaner --all --dry-run

# Run safe default maintenance (no prompts)
shield-cleaner --all
```

## Installation

### Via Yay (Recommended)

```bash
yay -S shield-cleaner
```

### Via AUR

```bash
git clone https://aur.archlinux.org/shield-cleaner.git
cd shield-cleaner
makepkg -si
```

### Manual Installation from Source

```bash
git clone https://github.com/reyanshrajmishra/shield-cleaner.git
cd shield-cleaner
sudo make install
```

### Local User Installation

```bash
git clone https://github.com/reyanshrajmishra/shield-cleaner.git
cd shield-cleaner
make local-install
```
*Note: Ensure `~/.local/bin` is in your PATH*

## Usage

### Interactive Mode (Default)
```bash
shield-cleaner
```
Prompts y/N for each operation. Declined operations are reported as skipped. Interactive mode requires a terminal.

### Safe Default Maintenance
```bash
shield-cleaner --all            # pacman cache, yay cache, journal, thumbnails, temp — no prompts
shield-cleaner --all --dry-run  # preview exactly that, changing nothing
```

`--all` never includes trash, developer caches, application caches, Flatpak or Snap. `--all` also does **not** imply `--yes`: confirmation-gated modules you add explicitly (e.g. `--all --flatpak`, `--all --trash`, `--all --snap`, `--all --gradle`) still preview and prompt, unless you also pass `--yes`.

### Dry Run
```bash
shield-cleaner --dry-run --pacman --journal 500M   # preview selected modules
shield-cleaner --dry-run                            # no module = preview the --all set
```
Dry-run never modifies anything and never invokes `sudo`.

### Selective Cleaning
```bash
shield-cleaner --pacman --yay --yes     # package caches only
shield-cleaner --journal 100M           # vacuum journal to 100MB (plain `M`/`G` suffix)
shield-cleaner --dev --yes              # developer caches (explicit)
shield-cleaner --apps --yes             # Discord + browser disposable caches (explicit)
shield-cleaner --trash                  # prompts before emptying trash
shield-cleaner --flatpak                # Flatpak previews unused refs, then asks
shield-cleaner --snap --dry-run         # list disabled Snap revisions, remove nothing
```

### All Options

```bash
shield-cleaner [OPTIONS]

Options:
    -a, --all           Safe default maintenance, no prompts (system set)
    -y, --yes           Automatically confirm selected operations
    -d, --dry-run       Preview only; never modifies anything, never uses sudo
    -v, --verbose       Show command output and per-target details
    -q, --quiet         Suppress informational output (results/summary kept); overrides --verbose
    -h, --help          Show help message
    -V, --version       Show version

Modules:
    --pacman            Prune pacman cache with paccache (keeps 3 versions/package)
    --yay               Remove contents of ~/.cache/yay (AUR build trees) only
    --journal [SIZE]    Vacuum journal to SIZE (default: 200M; K/M/G/T suffix required, bare numbers rejected)
    --thumbnails        Clear ~/.cache/thumbnails contents
    --temp              systemd-tmpfiles --clean scoped to /tmp + /var/tmp rules only (+ --user)
    --trash             Empty trash (confirmation required unless --yes)
    --npm               Clear npm cache
    --pnpm              Prune unreferenced packages from the pnpm store
    --bun               Clear Bun package cache
    --gradle            Clear ~/.gradle/caches (deps re-download; prompted)
    --discord           Clear disposable Discord caches (skipped if running)
    --browser-cache     Clear disposable Chrome/Chromium caches only (skipped if running)
    --flatpak           Uninstall unused Flatpak runtimes (preview + confirm)
    --snap              Remove disabled Snap revisions only (preview + confirm)

Categories:
    --system            pacman, yay, journal, thumbnails, temp
    --dev               npm, pnpm, bun, gradle
    --apps              discord, browser-cache
```

Exit status: `0` success/skips only, `1` at least one operation failed, `2` usage error, `130` interrupted.

## What Gets Cleaned

| Operation | Description | Needs sudo |
|-----------|-------------|------------|
| Pacman cache | `paccache -r` keeping the 3 newest versions of each package; conservative `pacman -Sc` fallback if `paccache` is missing | Yes |
| Yay cache | Removes *contents* of `~/.cache/yay` (downloaded AUR sources/build trees; next build re-downloads). Never touches the pacman cache | No |
| Journal logs | `journalctl --vacuum-size=<SIZE>` (default `200M`; suffix required) | Yes |
| Thumbnails | Removes contents of `~/.cache/thumbnails` | No |
| Temp files | `systemd-tmpfiles --clean --prefix=/tmp --prefix=/var/tmp` (+ `--user`) — system part scoped to the `/tmp`/`/var/tmp` age rules only (unrelated system rules such as `/var/cache/man` are not processed); the user part intentionally processes all user tmpfiles rules (e.g. `$XDG_RUNTIME_DIR` varlink rules) with the identical command in preview and execution; only files older than the configured age rules; `/tmp` is never wiped wholesale | System part: yes |
| Trash | `gio trash --empty`, falling back to clearing XDG `Trash/files` + `Trash/info` where gio/GVfs is unavailable. Confirmation required unless `--yes` | No |
| npm cache | `npm cache clean --force` (packages re-download on next install) | No |
| pnpm store | `pnpm store prune` (unreferenced packages only) | No |
| Bun cache | `bun pm cache rm` (packages re-download on next install) | No |
| Gradle caches | Removes contents of `~/.gradle/caches` — **warning:** forces dependency re-downloads and can break offline builds. Prompted unless `--yes` | No |
| Discord cache | Disposable dirs only: `Cache`, `Code Cache`, `GPUCache`, `DawnGraphiteCache`, `DawnWebGPUCache` under the Discord config dir | No |
| Browser cache | Disposable dirs only, by exact name under each Chrome/Chromium profile: `Cache`, `Code Cache`, `GPUCache`, `DawnGraphiteCache`, `DawnWebGPUCache`, plus top-level `GrShaderCache`/`GraphiteDawnCache` | No |
| Flatpak unused | Previewed **per installation** (system and user separately) via no-change preview runs (stdin EOF aborts Flatpak’s own prompt after listing that installation’s refs), then confirmed; execution removes unused refs per previewed installation (`--assumeyes` with `--yes`). Declining/EOF is reported as skipped | No |
| Snap disabled | `snap remove --revision=<n> <snap>` for disabled revisions only, listed before removal | Yes |

## Safety Behavior (v2.0)

- **Never deletes all of `~/.cache`, `/tmp` or `/var/tmp`.** Directory contents are removed only from explicit, validated per-module cache directories (candidate symlinks and paths escaping the expected parent are refused, containment is revalidated immediately before deletion, and removal never crosses filesystem mount boundaries — a mounted entry inside a cache dir is not descended into).
- **Never clears the pacman cache twice.** `--yay` only cleans yay's own build cache; `--pacman` (via `paccache`, keeping 3 versions per package) is the only pacman-cache operation, and the old wipe-everything mode is gone. Both modules also skip while a pacman/yay transaction is active or `/var/lib/pacman/db.lck` exists (fail-closed if that cannot be checked).
- **Browser profiles are sacred.** Browser cleanup targets a fixed allowlist of disposable cache directory *names* only. Profiles, IndexedDB, Service Workers, File System storage, sessions, cookies and website data are never touched.
- **Projects are never touched.** No operation deletes project directories, Git repositories, `node_modules` in projects, Android SDKs, Rust toolchains or documents. Developer modules only clear each tool's own cache/store via the tool itself (or, for Gradle, its dedicated `caches` dir, and only when no Gradle daemon/build is active).
- **Running applications are skipped, never killed.** Discord/Chrome/Chromium (exact process-name detection, re-checked immediately before deletion), a running `yay`/pacman transaction, and an active Gradle daemon (detected via daemon cmdline/locks — the daemon runs as Java) cause their modules to be skipped with a reason.
- **Measured results.** Freed space is the clamped before/after difference of the actual target — it can never be reported negative, and failed operations are listed separately with a non-zero exit status. Dry-run totals are estimates over measurable targets only and say so when some operations cannot be estimated.
- **Environment paths must be absolute.** `HOME` must be a non-empty absolute path; relative `XDG_*_HOME` values are ignored in favour of the `HOME`-based defaults — a relative cache path is never resolved against the current directory.
- **Remaining limitations (fail-closed):** the yay cache path is the default `~/.cache/yay` (a custom yay `--cachedir` is not parsed); tool-reported npm/pnpm/bun cache paths outside HOME/passwd-home/XDG roots are refused; the Flatpak preview stops at the first installation's prompt when both system and user installs have unused refs; a signal sent only to the cleaner takes effect at the next wait/read boundary for captured commands.
- **Removed options:**
  - `--cache` (blanket `~/.cache` deletion) was removed; use the targeted modules instead.
  - `--ram` is deprecated: dropping kernel RAM caches does not reclaim disk space. It is accepted as a no-op with an explanation, for compatibility.

## Examples

```bash
# Weekly safe maintenance (preview first)
shield-cleaner --all --dry-run
shield-cleaner --all

# Check what would be cleaned, verbosely
shield-cleaner --system --dry-run -v

# Clean only package caches before a system upgrade
shield-cleaner --pacman --yay

# Aggressive journal cleanup
shield-cleaner --journal 25M --dry-run

# Developer caches, explicitly, without prompts
shield-cleaner --dev --yes

# Just thumbnails (no sudo needed)
shield-cleaner --thumbnails --yes
```

## Requirements

Required (package `depends`):

- **bash**, **coreutils**, **findutils** (`find`), **gawk** (`awk`), **grep**, **pacman**, **procps-ng** (`pgrep`/`ps`, running-app detection), **sed**, **systemd** (`journalctl`, `systemd-tmpfiles`), **util-linux** (`flock`, Gradle lock probe)

Optional (`optdepends`, feature-detected at runtime — missing tools skip their module gracefully):

- **pacman-contrib** — `paccache` (preferred pacman pruning; without it a conservative `pacman -Sc` fallback is used)
- **sudo** — required as non-root for pacman/journal/temp/snap operations
- **yay** — AUR helper cache module
- **npm**, **pnpm**, **bun**, **gradle** — developer cache modules
- **flatpak**, **snapd** — unused-runtime modules
- **glib2** (`gio`) — preferred trash emptying (XDG fallback otherwise)
- **ncurses** (`clear`) — cosmetic terminal clearing in tty only (graceful without)

## Building from Source

### Prerequisites
Ensure you have `make` and `git` installed on your system.

### Build Commands

```bash
# Clone the repository
git clone https://github.com/reyanshrajmishra/shield-cleaner.git
cd shield-cleaner

# Syntax-check + dry-run test (changes nothing)
bash -n shield-cleaner.sh
make test

# Install system-wide (requires sudo)
sudo make install

# Install to custom prefix
sudo make install PREFIX=/usr/local

# Install for current user only
make local-install

# Create an Arch Linux package
makepkg -si

# Uninstall
sudo make uninstall

# Clean build artifacts
make clean
```

### Makefile Targets

| Target | Description |
|--------|-------------|
| `install` | Install to system (default: `/usr/local/bin`) |
| `uninstall` | Remove from system |
| `test` | Run dry-run test with verbose output (changes nothing) |
| `local-install` | Install to `~/.local/bin` |
| `clean` | Remove build artifacts |

### Package Structure

```
shield-cleaner/
├── shield-cleaner.sh     # Main executable script
├── Makefile              # Build configuration
├── PKGBUILD              # Arch Linux package specification
├── LICENSE               # MIT License
├── README.md             # Documentation
└── src/                  # Source symlinks for package building
```

## Development

### Testing Changes

```bash
# Run in dry-run mode to test without making changes
./shield-cleaner.sh --all --dry-run -v

# Test specific features
./shield-cleaner.sh --pacman --dry-run
./shield-cleaner.sh --journal 25M --dry-run

# Verify dry-run safety with a fixture HOME: files must survive --dry-run
# and only the targeted module paths may change on a real run.
```

### Script Features

- Modular Bash functions (one per cleanup module) with quoted argv execution — no shell-string execution anywhere
- Dry-run branch before any privileged or destructive command in every module
- Path validation (realpath containment, symlink refusal) before emptying any directory
- Before/after size measurement clamped at zero; per-module success/skipped/failed accounting
- Interactive, automated, category and single-module modes

## Contributing

Contributions are welcome! Here's how you can help:

1. **Report Bugs**: Open an issue with detailed information
2. **Suggest Features**: Propose new cleaning operations or improvements
3. **Submit Pull Requests**:
   - Fork the repository
   - Create a feature branch (`git checkout -b feature/amazing-feature`)
   - Test your changes with dry-run mode first (`make test`)
   - Commit your changes (`git commit -m 'Add amazing feature'`)
   - Push to the branch (`git push origin feature/amazing-feature`)
   - Open a Pull Request

### Development Guidelines

- Follow existing code style and formatting
- Test all changes with dry-run mode first
- Update documentation for new features
- Maintain the safety rules in the script header (dry-run purity, allowlists, no blanket deletion)
- Add comments for complex logic

## Changelog

### Version 2.0.0

- Complete safety rewrite: dry-run can no longer modify anything (including via `sudo`)
- Removed shell-string command execution, blanket `~/.cache`/`/tmp` deletion, the pacman-cache wipe mode, and double pacman-cache clearing between the pacman/yay modules
- Pacman cache now pruned with `paccache` (keeps 3 versions/package) with a conservative fallback; yay module cleans only `~/.cache/yay`
- Journal vacuum default raised to `200M`; temp cleanup via `systemd-tmpfiles --clean` age rules
- New modules: npm, pnpm, bun, gradle, discord, browser-cache, flatpak, snap — plus `--system`/`--dev`/`--apps` categories
- Running applications (Discord, Chrome/Chromium, yay) are detected and skipped, never killed
- Accurate reporting: detected sizes up front, measured freed space (never negative), success/skipped/failed summaries, meaningful exit codes
- `--ram` deprecated (no-op with explanation); `--cache` removed with guidance to targeted modules
- Pre-release hardening: mount-boundary-safe deletion, pacman/yay transaction and Gradle-daemon protection, `--all` no longer implies `--yes`, strict journal-size and XDG/HOME validation, Flatpak/Snap/tool-path handling fixes, complete runtime dependencies

### Version 1.0.x

- Initial releases with interactive/automated modes and basic cache cleanup

## License

MIT License

## Author

Created by **SHIELD Intelligence** — https://shieldintelligence.in

**Organization:** SHIELD Intelligence (https://shieldintelligence.in)
**Project maintained by:** Reyansh Raj Mishra  
**Repository:** https://github.com/reyanshrajmishra/shield-cleaner  
**AUR Package:** https://aur.archlinux.org/packages/shield-cleaner

---

**"You're in control."**
