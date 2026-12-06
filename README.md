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

Install `base-devel`, clone the AUR repository, enter this directory and run:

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

This directory is a separate Git repository on branch `master`, as required
for AUR submission. Publish the upstream commit first, then build from its public
Git URL with checksum checks enabled before pushing the recipe to AUR. Keep
upstream history intact: squash merges can make the revision count regress.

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

### Source and acceptance evidence

Pinned source: `27e710f6018457bbe2f1d02675292fa0e2aa01f1`
Package version: `0.5.3.r93.g27e710f-1`

The application passed 653 checks with zero skips using the trusted package
inputs. Its Python 3.11 core profile also passed, with optional GUI and package
checks covered by the full host run. The pinned commit adds publication-sequence
documentation to the tested application tree; the release checks passed again.

The portable desktop was verified in an Arch/KDE Plasma Wayland VM. Actual
Omarchy Quattro imports and Quickshell panel/helper lifecycle were verified
under isolated headless labwc, including malformed output, EOF and helper restart.
This does not establish full Hyprland-session acceptance or universal client
support. The upstream acceptance documents describe the remaining limits.

Namcap cannot resolve the generated Python entrypoint's dotted function name or
detect every Qt runtime dependency statically. Earlier package assembly checks
verified the actual launcher and module; SVG and Wayland dependencies remain
declared.

Final public-source verification on 2026-12-06 passed for the pinned commit:

- Clean fetch from the public GitHub URL and fixed source checksum passed.
- `makepkg --cleanbuild --log --noconfirm` passed 653 tests in 165.771 seconds,
  with zero skips using the trusted inputs, then assembled the package.
- Source validation passed for 117 files. GitHub's Python 3.11 and 3.14 checks
  also passed on the same commit.
- Archive inspection confirmed the launcher, desktop entry, icon, Python module
  and private Node helper. The extracted launcher ran outside the checkout and
  loaded the five-skill demo offscreen with the correct title and icon.
- Final Astra review accepted at 9/10. Neon accepted at 9.5/10 after its bounded
  second round closed the marketplace-migration and AUR publication findings.

The package was staged for verification; it was not installed on the host.
