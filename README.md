# synology-note-station-v3

AUR package for the 3.x Synology Note Station desktop client.

This is a **separate package** from [`synology-note-station`](https://aur.archlinux.org/packages/synology-note-station),
which ships the 2.x client. Installing or updating this package does **not**
upgrade or remove the 2.x client, and the 2.x package will not be updated to
3.x.

## Upgrading from 2.x

Version 3.0 is a rewritten Electron client. It cannot import the local database
of the 2.x client, and it only works with Note Station on **DSM 7.0 or newer**.

1. Open your current 2.x client (2.2.6 or earlier) and click **Sync Now** until
   all notes are on the NAS. Notes that only exist locally are **not** imported
   by 3.x.
2. Check that Note Station on your NAS runs on DSM 7.0 or newer. If you are on
   DSM 6, stay on `synology-note-station`; 3.x will not work.
3. Install this package. Both clients can be installed side by side:
   - 2.x keeps its application copy and notes in `~/.syno_ns_app`
     (`.note_data`).
   - 3.x stores its data in `~/.config/synology-note-station-client-v2`.
   - Nothing is overwritten by the upgrade.
4. Verify that your notes are present in 3.x, then remove the old package:

   ```bash
   pacman -Rns synology-note-station
   ```

## Packaging notes

- `x86_64` only; i686 is not built by upstream anymore.
- Upstream installs to `/opt/Synology Note Station Client/` and names the
  binary and desktop file `synology-note-station-client-v2` (its own naming).
  The package also provides `/usr/bin/synology-note-station-v3` as a
  convenience symlink.
- The application checks Synology's update server on startup but cannot write
  to `/opt`, so self-updates do not apply; updates come through this package.

## Build

```bash
# Test PKGBUILD
namcap PKGBUILD

# Build
makepkg

# Test artifact
namcap <package file name>.pkg.tar.*

# Install
pacman -U <package file name>.pkg.tar.*

# Regenerate SRCINFO (required by the AUR before pushing)
makepkg --printsrcinfo > .SRCINFO
```

## Updating the package

Upstream publishes new builds under
`https://global.synologydownload.com/download/Utility/NoteStationClientV2/<version>/Linux/x86_64/`.

1. Set `pkgver` to the upstream version with `_` instead of `-`, e.g. `3.0.0_930`.
2. Update `sha256sums` (`sha256sum <downloaded .deb>`).
3. Regenerate `.SRCINFO`, build, and install the result to verify.
4. Commit and push to the AUR:

   ```bash
   git add PKGBUILD .SRCINFO
   git commit -m "feat: update to version <version>"
   git push origin master
   ```
