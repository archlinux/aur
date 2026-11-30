# Agent & Developer Rules for paru-wrapper-git

- **AUR Packaging Sync**: Keep `PKGBUILD`, `paru-wrapper.install`, and `.SRCINFO` synchronized (`makepkg --printsrcinfo > .SRCINFO` after any `PKGBUILD` change).
- **Upstream Source**: Application code lives in `https://github.com/Vikyek/paru-wrapper`; only packaging files belong here.
- **Build Artifacts**: Never commit `src/`, `pkg/`, `paru-wrapper/`, or `*.pkg.tar.*` build artifacts.
