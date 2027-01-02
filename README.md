# muxo — AUR package

AUR package for [Muxo](https://www.muxoapp.com), "media player for your own media servers". Upstream ships prebuilt binaries only (a jpackage app-image: bundled JRE, libmpv/FFmpeg, SDL3, CEF), so this is a **binary repack of the upstream `.deb**: `data.tar.xz` unpacked into `/opt/muxo`, docs moved to `/usr/share/licenses/muxo`, the `/usr/bin/muxo` symlink kept as shipped.

- **AUR:** `ssh://aur@aur.archlinux.org/muxo.git` (branch `master`) · **mirror:** `git@github.com:cwtopel/muxo.git`
- **Maintainer:** cwtopel · `arch=(x86_64 aarch64)`
- **License:** upstream AppStream metadata declares `LicenseRef-proprietary`; third-party parts ship under `/usr/share/licenses/muxo`.

## Bumping to a new upstream version

1. Check `https://www.muxoapp.com/downloads/latest.json` — the `linux` section carries per-arch version/build (x64 and arm64 builds differ; the top-level `file` field is one arch only).
2. The `.deb`s stay at `https://www.muxoapp.com/downloads/linux/Muxo-$pkgver-$build-linux-{x64,arm64}.deb` even after upstream switches the listed artifact to AppImage — HEAD-probe both before repacking. Deb control `Version` is `X.Y.Z+build`.
3. Download both `.deb`s here, `sha256sum` them.
4. Edit `PKGBUILD`: `pkgver`, `_build` (x64), the `source_aarch64` build number, `pkgrel` (reset to 1 for a new version), both `sha256sums_*`.
5. Verify the layout is unchanged (`ar x` → control + `data.tar.xz` listing: `/opt/muxo` version-free, symlink, doc licences) before reusing `package()`.
6. `makepkg --printsrcinfo > .SRCINFO && makepkg -f`; `namcap` should show only the known-benign profile (`/opt` path E, java-runtime false-positive E).
7. Upgrade locally with `pkexec pacman -U --noconfirm /home/chris/projects/muxo/muxo-<ver>-<rel>-x86_64.pkg.tar.zst` (absolute path — relative fails under pkexec's root cwd); smoke-test the window; commit + push both remotes; verify on the AUR package page (the RPC Version field lags).

Full procedure, history, and landmines: Trilium note "Muxo AUR package — bump procedure & history" (label `projectNote=muxo`).