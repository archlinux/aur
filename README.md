# `leno-bin` (Arch Linux / AUR)

This directory contains the template `PKGBUILD` and `.SRCINFO` for the **`leno-bin`** AUR package (prebuilt `x86_64` binary from GitHub Releases).

## First-time setup (AUR)

1. Create an account on <https://aur.archlinux.org> if you don't have one yet.
2. Generate a dedicated SSH key for GitHub Actions to push updates to AUR:
   ```bash
   ssh-keygen -t ed25519 -C "github-actions@leno-aur" -f ~/.ssh/aur_leno -N ""
   ```
3. Add the **public** key (`~/.ssh/aur_leno.pub`) to your AUR account profile (**My Account → SSH Public Key**).
4. Clone the new AUR package repo and make the initial push:
   ```bash
   git clone ssh://aur@aur.archlinux.org/leno-bin.git /tmp/aur-leno-bin
   cp packaging/aur/leno-bin/PKGBUILD packaging/aur/leno-bin/.SRCINFO /tmp/aur-leno-bin/
   cd /tmp/aur-leno-bin
   git add PKGBUILD .SRCINFO
   git commit -m "Initial import: leno-bin 0.1.0"
   git push -u origin master
   ```
   *(If the first release is already published, update `sha256sums_x86_64` and run `makepkg --printsrcinfo > .SRCINFO` before pushing — or simply trigger the `Update AUR (leno-bin)` GitHub Action manually.)*

## Automatic updates on every GitHub Release

Add these secrets in GitHub → **Settings → Secrets and variables → Actions**:

- `AUR_SSH_PRIVATE_KEY`: full contents of `~/.ssh/aur_leno` (private key).
- `AUR_USERNAME` *(optional)*: Git commit author name (defaults to `github-actions[bot]`).
- `AUR_EMAIL` *(optional)*: Git commit author email (defaults to `github-actions[bot]@users.noreply.github.com`).

Once configured, [`.github/workflows/update-aur.yml`](../../../.github/workflows/update-aur.yml) runs automatically whenever a GitHub Release is published, downloads the `*_amd64.deb` asset, computes its real SHA-256 checksum, updates `PKGBUILD` and `.SRCINFO`, and pushes to `ssh://aur@aur.archlinux.org/leno-bin.git`.
