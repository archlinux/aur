# arch-sdcard-updater

A space-aware incremental package updater for Arch Linux on SD cards and other space-constrained storage.

## Why

`pacman -Syu` fails with "not enough disk space" on small drives. This script runs a normal full upgrade when it fits, and otherwise updates in small steps, stopping gracefully when free space drops below a configurable threshold.

Works on any space-constrained drive — SD cards, USB sticks, external HDDs. Also useful when a neglected Arch install has a mess of stale keys causing PGP signature failures: the keyring is refreshed automatically at the start of every run.

## Features

- Room for everything: one normal `pacman -Su`, the way Arch is meant to be updated
- No room: small steps, each with every package that has to move along (see "Small steps")
- After each step: checks that `pacman`, `sudo`, `kmod` and `systemd` still find their libraries and that the boot image was built without errors. If not, it stops, says not to reboot, and shows how to repair
- Priority tiers: critical packages (glibc, systemd, pacman) go first
- Adaptive sort: coverage mode (smallest-first) by default; survival mode (largest-first) when free space is critically low
- Timeouts: 5 min per package for repo downloads, 120 min for AUR builds. Installing is never cut off
- SSH resilience: auto-relaunches inside a named tmux session when run over SSH; survives disconnects
- `--skip-heavy` flag: skips AUR packages above a configurable installed size threshold (default 500MB)
- Config backfill: missing config keys are added automatically on upgrade — no manual migration needed
- Detects and auto-removes orphaned packages with no dependents
- Flags orphans still required by other packages, with instructions
- Refreshes the keyring before every run to avoid PGP signature failures
- Logs successes, skips, and failures separately per run
- AUR support via yay, fully non-interactive

## Small steps

Arch only supports full upgrades. Updating packages one by one can remove a library that installed programs still need, and pacman can't always tell, because many packages declare just "openssl" and not the exact library version. That can take out `sudo`, `pacman` or the boot image.

So before each step the script reads the programs and libraries themselves: what they need, what they provide, and what the step would change. Packages that would break join the same step. If a step doesn't fit on the disk, none of it is installed; it is reported as held, with the space it needs. AUR packages wait until nothing is held.

While packages are held, don't install or update single packages with `pacman -S`: free some space and run `sdupdate` again.

Limits: programs that load a library by themselves while running (plugins) can't be seen this way, and packages without a newer build in the repos (most AUR packages) are only reported as needing a rebuild.

## Requirements

- `yay`
- `binutils`
- `tmux`
- `bash` 4+

## Install

### Via AUR (recommended)

```bash
yay -S arch-sdcard-updater
```

Both `arch-sdcard-updater` and `sdupdate` are available immediately — no further setup needed.

### Manual (clone and install)

```bash
git clone https://github.com/thefangeddeity/arch-sdcard-updater.git
cd arch-sdcard-updater
install -Dm755 arch-sdcard-updater.sh ~/.local/bin/arch-sdcard-updater
```

## Usage

```bash
sdupdate                # update everything
sdupdate --skip-heavy  # skip AUR packages above HEAVY_THRESHOLD_MB
```

## Configuration

Config file is auto-created at `~/.config/arch-sdcard-updater/config` on first run.

- `SPACE_THRESHOLD_MB` — stop when free space drops below this (default: 200)
- `SURVIVAL_MARGIN` — switch to largest-first when free space < smallest package × this (default: 2)
- `TIMEOUT_REPO_MIN` — timeout for repo downloads, in minutes per package (default: 5)
- `TIMEOUT_AUR_MIN` — per-package timeout for AUR builds in minutes (default: 120)
- `HEAVY_THRESHOLD_MB` — installed size threshold for `--skip-heavy` in MB (default: 500)

## Tests

`tests/run.sh` runs the script against a throwaway Arch root with its own small repo (needs Arch, `gcc` and `fakeroot`). It never touches the real system.

## License

GPL-3.0
