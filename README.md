# pixum-fotowelt (AUR) – maintainer notes

## Updating to a new upstream version

1. Check upstream (dry run, nothing is written):
   ```bash
   ./update-pkgbuild.sh
   ```
   - `[NEW]` – variant has a new version, `[OK]` – unchanged, `[SKIP]` – download failed (variant discontinued or renamed? check by hand).
   - `[WARN] … install.pl body … changed` – upstream respun the installer. Review the new body as in step 3; if the change is harmless, append the md5 to that `_scriptTailMd5sums[x.y]` list (space-separated).
   - `[ERROR]` – blocks writing; affects the default `Pixum` variant. Investigate before continuing.
2. Apply (needs `makepkg`, regenerates `.SRCINFO`):
   ```bash
   ./update-pkgbuild.sh -w
   ```
3. Review the new installer body when a `_scriptTailMd5sums` entry was added or extended. Do not read all of it – diff against the last reviewed version (the previous versioned `setup_*.tgz` stays in this directory):
   ```bash
   makepkg -o   # download and extract only
   m='AB HIER SOLLTE NICHTS MEHR GEAENDERT WERDEN'
   old=setup_Pixum_Fotowelt-<previous version>.tgz
   diff <(tar -xzOf "$old" install.pl | sed "0,/$m/d") <(sed "0,/$m/d" src/install.pl)
   ```
   Without an old file, list the risky spots instead:
   ```bash
   sed "0,/$m/d" src/install.pl | grep -nE 'system\(|`|qx|exec|eval|sudo|https?://|wget|curl|rm -|chmod|chown|/etc/|\$HOME|bashrc|crontab|systemctl|base64|pack\('
   ```
   Expected (as of 8.2):
   - `wget` from `$DOWNLOAD_SERVER`, followed by an `md5sum` comparison
   - plain-HTTP usage pings to `dls.photoprintit.com/api/feedback/…`
   - `7z x` into `$installDir`; `xdg-icon-resource`, `xdg-mime`, `xdg-desktop-menu`
   - running its own helpers from `$installDir` (AutoBookService, regedit, icon extractor)
   - `sudo apt/dnf/zypper install …` for libraries (no Arch entry, never runs here)
   - `system($1)` in `removePackage` (`command:` lines from its own install logs; `.log` is removed by `package()`)
   - `eval` of `translations.pl`

   Suspicious:
   - new hosts/URLs, especially outside `photoprintit.com`
   - downloads without (or with removed) md5 comparison
   - new `sudo`, or writes outside `$installDir` (`/etc`, `~/.bashrc`, crontab, systemd, autostart)
   - `eval`/`base64`/`pack` on downloaded data
   - new `system()` calls with variables from outside the script
4. Build and test in a clean state:
   ```bash
   makepkg -Cf
   ./namcap-check.sh
   sudo pacman -U pixum-fotowelt-*.pkg.tar.zst
   pixum-fotowelt
   ```
   Check that the app starts, a project opens, and the icon/desktop entry work.

   `namcap-check.sh` hides what is expected for this package: binaries in `/usr/share`, unstripped files (`!strip` on purpose), missing RELRO, and "dependencies" on libraries the package bundles itself (Qt, ffmpeg, libheif, openssl, …). Anything it still prints is worth a look – typically a new system library to add to `depends`. Do not run namcap on the PKGBUILD: it computes names at top level, which namcap's restricted shell cannot evaluate.
5. Commit and push:
   ```bash
   git --no-pager diff
   git add PKGBUILD .SRCINFO
   git commit -m "Update to <version>"
   git push
   ```

## Trust chain

| Step | Verified by |
|---|---|
| Setup file (`setup_*.tgz`) from `dls.photoprintit.com` | HTTPS + `sha256sums[0]` (default variant only) |
| Installer script `install.pl` | `check()`: download server must be `https://dls.photoprintit.com`, script body must match a reviewed `_scriptTailMd5sums` entry |
| Application payload | downloaded by `install.pl` over HTTPS; each file checked against the md5 list in the upstream index file |
| In-app update (`updater.pl`) | PKGBUILD from the AUR over HTTPS; setup file comes from the app, body is only checked if already known (warning otherwise) |

Upstream publishes no signatures, so TLS to `dls.photoprintit.com` is the root of trust.

## Notes

- The setup file URL is not versioned; upstream can replace it any time. If only the checksum changed, the script bumps `pkgrel`.
- `update-pkgbuild.sh` refuses to run unless `_productVariant` equals `_checksumVariant`.
- Never push with `_productVariant` set to anything other than `Pixum`.
- Known gaps for non-default variants and `_SETUP_FILE` builds (the default build is covered by `sha256sums[0]`): `check()` verifies neither `translations.pl` (executed via `eval`) nor the `install.pl` header beyond the `DOWNLOAD_SERVER` line.
