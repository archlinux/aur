# AGENTS.md

This file provides guidance to Qoder (qoder.com) when working with code in this repository.

## Overview

AUR (Arch User Repository) package for `qodercli-bin`, packaging the pre-built Qoder CLI binary for Arch Linux. Supports `x86_64` and `aarch64` architectures.

## Key Files

- `PKGBUILD` — Arch package build recipe. Downloads pre-built binaries from `download.qoder.com` and installs them to `/usr/bin/qodercli`.
- `.SRCINFO` — Auto-generated metadata from PKGBUILD. **Never edit manually.**
- `LICENSE` — Deterministic UTF-8 plain text of the complete English Terms of Service. `extract-license.py` renders the upstream article, including numbered sections, nested lists, dates, and link destinations.
- `qodercli.bash`, `qodercli.zsh`, `qodercli.fish` — Shell completion scripts. Maintained manually.

## Update Workflow

When user says "检查升级", "check update", or wants to update the package:

### 1. Fetch upstream info

```bash
curl -fsSL https://download.qoder.com/qodercli/channels/manifest.json
```

Extract from manifest:
- `latest` — new version string
- `sha256` for `os=linux, arch=amd64` — for x86_64
- `sha256` for `os=linux, arch=arm64` — for aarch64

```bash
work=$(mktemp -d)
curl -fsSL https://qoder.com/product-service -o "$work/product-service.html" &&
  python3 extract-license.py --baseline LICENSE "$work/product-service.html" > "$work/LICENSE" &&
  sha256sum "$work/LICENSE"
```

The scheduled `~/.local/bin/qodercli-update-check.sh` uses this same extractor before comparing checksums. Compare only successfully extracted text. A wrapper-only change leaves `LICENSE` and `pkgrel` unchanged. If the English title, date, numbered outline, lists, links, or final clause fail validation, stop the update and review the complete upstream article before adjusting the extractor.

The extractor compares each rendered paragraph and list item with the packaged `LICENSE`. Additional prose outside the recognized article and page chrome requires review. A run of deleted words (including alongside other edits), a single edit removing at least eight more tokens than it adds, or a net loss of at least one third of a line requires manual verification against the upstream English terms. The diagnostic identifies the affected line. Use the previously packaged license as the baseline until review is complete.

### 2. Compare and update PKGBUILD

**If version changed:**
- Update `pkgver=<new_version>`
- Reset `pkgrel=1`
- Update `sha256sums_x86_64=('<amd64_sha256>')`
- Update `sha256sums_aarch64=('<arm64_sha256>')`

**If LICENSE changed** (compare sha256):
- Replace `LICENSE` with the validated plain text
- Update `sha256sums=('<new_license_sha256>'` (first entry)
- If version didn't change: increment `pkgrel`

**Regenerate .SRCINFO** (only when `makepkg` is available):
```bash
makepkg --printsrcinfo > .SRCINFO
```

If `makepkg` is unavailable, do not overwrite `.SRCINFO` with an empty file.
Report that regeneration could not be performed and leave the existing file intact.

The release archives contain their own `LICENSE`. Keep automatic extraction disabled for both archives and unpack the selected archive into `release/` in `prepare()`. Install the packaged terms, upstream license, and notices separately. Review stale manifests, duplicate architecture entries, and same-version archive digest changes before publishing.

### 3. Check completions (only if version changed)

Reference sources:
- `qodercli --help`, `qodercli <subcommand> --help`
- https://docs.qoder.com/cli/using-cli

Run `python3 audit-completions.py /path/to/target/qodercli` to compare advertised commands and flags with actual Bash suggestions. Verify Fish and Zsh separately. The scheduled check uses the target CLI version and can extract the host binary from a digest-verified release archive. Update all three scripts when the CLI changes, and refresh their checksums.

Only run this audit after a version change (or a report of incorrect
completions). It is an informational compatibility check: a failed help
command must be recorded as skipped, not make the package update fail.

### 4. Validate

```bash
bash -n qodercli.bash
zsh -n qodercli.zsh   # only when zsh is installed
fish -n qodercli.fish # only when fish is installed
namcap PKGBUILD       # only when namcap is installed
makepkg -si  # optional: local test build
```

Missing optional tools (`makepkg`, `zsh`, `fish`, `namcap`) must be reported as
skipped checks, not treated as update failures. Continue to the final status
report after recording them.

### 5. Commit

Use conventional commits format.

### 6. Push

After committing changes, always push to AUR: `git push`

## Other Commands

```bash
makepkg --printsrcinfo > .SRCINFO  # Regenerate after manual PKGBUILD edits
makepkg -si                        # Test-build locally
namcap PKGBUILD                    # Validate PKGBUILD
```

## Workflow Notes

- When `pkgver` changes, `pkgrel` resets to `1`.
- When only the LICENSE changes (no version bump), `pkgrel` is incremented.
- `.SRCINFO` must always be regenerated and committed alongside any PKGBUILD change.
- Checksums (`sha256sums_x86_64`, `sha256sums_aarch64`, `sha256sums`) must match the actual source files.
- After a version bump, check if new CLI commands/flags were added and update the shell completion scripts accordingly.
- This package conflicts with `qoder-cli` (a hypothetical source-built variant). The binary is installed as `/usr/bin/qodercli`.
- **AUR repositories must not contain subdirectories.** All files must be at the repo root.
- `source+=()` and `sha256sums` arrays must stay in the same order (LICENSE, bash, zsh, fish).
- AUR repo — changes are published via `git push` directly (no pull requests).

## Updating Shell Completions

After a `pkgver` bump or when completions are reported incorrect, update all three scripts (`qodercli.bash`, `qodercli.zsh`, `qodercli.fish`) consistently:

1. Discover new/changed/removed commands or flags via:
   - `qodercli --help` and each subcommand's `--help` (recursively for `mcp` sub-subcommands)
   - https://docs.qoder.com/cli/using-cli
2. Update all three scripts, following existing patterns in each file
3. Validate syntax: `bash -n qodercli.bash && zsh -n qodercli.zsh && fish -n qodercli.fish`

`wiki` is an authenticated external command: `qodercli wiki --help` exits
non-zero when the CLI is not logged in. Do not run its subcommand help during
an unauthenticated package check; retain `wiki` in the completion scripts from
the root help output. More generally, run help probes independently (do not
use `set -e` for them) and report authentication-gated probes as skipped.

### CLI Structure

```
qodercli [flags]
qodercli <command> [flags]
```

Discover actual commands/subcommands/flags via `qodercli --help`, `qodercli <command> --help`, etc. Exclude the `completion` command from completion scripts (it doesn't work correctly).

When programmatically checking that root commands have completions, parse only
the contiguous `Commands:` section of the root `qodercli --help` output: stop
at its first blank line and accept only the command-name field. Do not scan all
help output or subcommand help, since prose such as `directory.` can otherwise
be mistaken for a command and cause a false failure.

### Flag Type Mapping

| Type | Bash | Zsh | Fish |
|------|------|-----|------|
| bool | `compgen -W` | `'[desc]'` | (no `-r`) |
| enum | `compgen -W "a b c"` | `:label:(a b c)` | `-r -a 'a b c'` |
| string | return (no completion) | `:label:` | `-r` |
| file | `compgen -f` | `:file:_files` | `-r -F` |
| dir | `compgen -d` | `:dir:_directories` | `-r -F` |
