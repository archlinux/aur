# Maintainer: Sanjaya Danushka <neoarch.app@gmail.com>
pkgname=neoarch-git
pkgver=3.2.0.r0.g0000000
pkgrel=1
pkgdesc="NeoArch Package Manager for Arch Linux (beta channel for dev builds; use 'neoarch' for stable)"
arch=('any')
url="https://github.com/sanjayadanushka712/Neoarch"
license=('GPL-3.0-or-later')
# Core runtime — the app cannot work without these
depends=('python-pyqt6' 'python-requests' 'python-keyring' 'python-defusedxml' 'qt6-svg' 'git')
# Optional integrations — features degrade gracefully if absent
optdepends=('pacman-contrib: Fresh repository update checks without sudo (checkupdates)'
            'fakeroot: Required by checkupdates for rootless update checks'
            'yay: AUR updates and builds (paru also works)'
            'curl: Network downloads, news and API access'
            'flatpak: Flatpak installs and updates'
            'nodejs: Discover page (npm)'
            'npm: Discover page (npm)'
            'python-pipx: pipx-installed Python apps'
            'docker: Docker page'
            'fwupd: Firmware updates'
            'gnome-keyring: Save sudo password'
            'reflector: Mirror ranking (fastest mirrors)'
            'pacman-mirrors: Mirror ranking on Manjaro'
            'timeshift: Snapshots before updates'
            'snapper: Snapshots before updates (BTRFS)'
            'btrfs-progs: BTRFS snapshots'
            'libnotify: Desktop notifications'
            'xdg-utils: Open files and links'
            'make: Build AUR packages'
            'go: Build Go AUR packages'
            'rust: Build Rust AUR packages (cargo)'
            'bleachbit: Deep system cleanup')
makedepends=('git')
provides=('neoarch')
conflicts=('neoarch')
install=neoarch-git.install
source=("git+https://github.com/sanjayadanushka712/Neoarch.git#branch=dev")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/Neoarch"
  # .r<count> is monotonic so pacman vercmp always sees newer pushes as
  # upgrades; the hash suffix stays only for traceability.
  local tag rev hash
  tag=$(git describe --tags --abbrev=0 2>/dev/null || echo "3.2.0")
  rev=$(git rev-list --count HEAD 2>/dev/null || echo "0")
  hash=$(git rev-parse --short=7 HEAD 2>/dev/null || echo "0000000")
  printf "%s.r%s.g%s" "$(echo "$tag" | sed 's/^v//;s/-/./g')" "$rev" "$hash"
}

package() {
  cd "$srcdir"
  # Install to /opt/neoarch
  install -d "$pkgdir/opt/neoarch"
  cp -r Neoarch "$pkgdir/opt/neoarch/"
  for theme in evergreen ember glacier aero lagoon moss sakura crystal halloween; do
    rm -f "$pkgdir/opt/neoarch/Neoarch/assets/themes/backgrounds/neoarch-pro-$theme.jpg"
  done
  # Make scripts executable
  chmod +x "$pkgdir/opt/neoarch/Neoarch/scripts/install_arch_deps.sh"
  chmod +x "$pkgdir/opt/neoarch/Neoarch/bin/neoarch.sh"
  chmod +x "$pkgdir/opt/neoarch/Neoarch/scripts/install_desktop_entry.sh"
  # GUI on PATH as `neoarch`, CLI as `neoarch-cli` and the short `neo`
  install -d "$pkgdir/usr/bin"
  ln -s /opt/neoarch/Neoarch/bin/neoarch.sh "$pkgdir/usr/bin/neoarch"
  ln -s /opt/neoarch/Neoarch/bin/neoarch-cli "$pkgdir/usr/bin/neoarch-cli"
  ln -s /opt/neoarch/Neoarch/bin/neoarch-cli "$pkgdir/usr/bin/neo"
  # Install desktop file
  install -Dm644 "$pkgdir/opt/neoarch/Neoarch/packaging/io.github.sanjayadanushka712.NeoArch.desktop" "$pkgdir/usr/share/applications/neoarch.desktop"
  # Install icon
  install -Dm644 "$pkgdir/opt/neoarch/Neoarch/assets/icons/app/icon.png" "$pkgdir/usr/share/pixmaps/neoarch.png"
  # Install license
  install -Dm644 "$pkgdir/opt/neoarch/Neoarch/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
