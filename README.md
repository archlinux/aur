# SyncAgentSkills Arch package

`sync-agent-skills` packages the SyncAgentSkills desktop app from
[Firstp1ck/sync-agent-skills](https://github.com/Firstp1ck/sync-agent-skills).
Omarchy is not a dependency. The existing AUR `skills-manager` packages a
separate project with plural commands; it is not replaced by this package.

This recipe builds one fixed Git commit and verifies its SHA-256. It does not
track a moving branch, so it has no `-git` suffix. The package's revision suffix
distinguishes the candidate from the old Omarchy-only `v0.5.3` tag. The app still
reports version `0.5.3`.

## Install

After the pinned commit is available from the public upstream repository,
install `base-devel`, enter this directory and run:

```bash
makepkg --syncdeps --install
```

`--syncdeps` installs missing runtime, build and test dependencies through
Pacman. Optional dependencies are not installed automatically. On this host,
run builds through the shared resource launcher:

```bash
t3-build makepkg --syncdeps --install
```

Open **SyncAgentSkills** from the application menu or run `sync-agent-skills`.
Installation does not launch the app or modify agent settings or existing skills.
The first scan is read-only. Initialization, linking and settings changes require
reviewed previews and approval in the app.

This package provides and conflicts with the earlier local `skill-manager` and
`omarchy-skill-manager` packages because they own overlapping Python files. Pacman
handles the replacement; there are no install/uninstall hooks. Existing user
state stays at `$XDG_DATA_HOME/omarchy-skill-manager`, project state stays at
`.omarchy-skills`, and the Omarchy plugin ID remains `firstpick.skill-manager`.

Pi/OMP profile integration needs Node and separately installed supported
setup-skills and pi-utils versions. The package does not install AI clients,
extensions or skills. Uninstalling leaves originals, managed links and private
catalog/recovery data. Use the app to unlink unwanted deployments first.

## Verification and publication

The package runs the upstream tests offscreen, validates the desktop entry and
runs the source release validator. Real Pi/OMP integration checks need the
upstream trusted inputs `SKILL_MANAGER_TEST_PI_UTILS`,
`SKILL_MANAGER_TEST_PI_PACKAGE` and optionally
`SKILL_MANAGER_TEST_SETUP_SKILLS`; upstream reports skips when they are absent.
These test packages are never installed or discovered automatically.

The parent `aur-packages` repository intentionally ignores package working
directories. This directory is a separate Git repository. No AUR upload, upstream
push or host installation is part of package preparation. An unpublished pinned
commit must become publicly reachable before submission. Local validation uses
a mirror of that exact commit with the unchanged recipe and checksum checks.

When changing the commit, update the version and checksum, build and inspect the
package, then regenerate metadata:

```bash
makepkg --printsrcinfo > .SRCINFO
namcap PKGBUILD
namcap ./sync-agent-skills-*.pkg.tar.zst
pkgctl license check
```

Preparation follows the locally installed Arch Wiki's AUR submission guidelines,
Arch package guidelines, PKGBUILD reference and Creating packages guide. These
are under `/usr/share/doc/arch-wiki/html/en/`. Dependency declarations and fixed
Git-source checksums also follow the installed makepkg handler and upstream
`pyproject.toml`.

### Prepared candidate

Verified locally on 2026-12-06 from source
`aef1a0e230e1a4ddd9d92bf12753ef159e155b1b`:

- Fixed source checksum and generated `.SRCINFO` matched.
- Full makepkg build passed 652 tests in 163.701 seconds, with zero skips using
  the trusted test inputs. Release validation, recipe lint and REUSE checks passed.
- The packaged launcher opened the app offscreen from isolated staging outside
  the checkout. The desktop entry, icon, Python module and GUI title matched.
- Fresh independent Sol review found no rename or recipe defects.

Namcap cannot resolve the generated Python entrypoint's dotted function name or
detect every Qt runtime dependency statically. The packaged module and actual
launcher were verified; SVG and Wayland dependencies remain declared. Native
Omarchy lifecycle remains unverified on this host.

This is a prepared local package, not an AUR publication or system installation.
