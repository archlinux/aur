# Maintainer: Miguel Cerrato <miguel.cerrato.es@gmail.com>
pkgname=clean-util-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="GUI and CLI to scan and clean caches, snapshots and containers on Linux."
arch=('x86_64')
url="https://github.com/mijocecr/clean-util"
license=('MIT')
provides=('clean-util')
conflicts=('clean-util')

depends=(
  'glibc'          # Base runtime
  'gcc-libs'       # libstdc++/libgcc_s used by the .NET apphost
  'sudo'           # System cache and snapshot cleanup
  'systemd'        # journalctl (system journal and coredumps)
  'util-linux'     # findmnt
  'xdg-utils'      # xdg-open (open a file's folder)
)

optdepends=(
  'pacman-contrib: paccache for safer package cache trimming'
  'flatpak: unused Flatpak runtime cleanup'
  'snapd: disabled Snap revision cleanup'
  'docker: stopped container, dangling image and unused volume cleanup'
  'podman: stopped container, dangling image and unused volume cleanup'
  'snapper: Snapper snapshot discovery and deletion'
  'btrfs-progs: native Btrfs snapshots and quota control'
)

options=('!debug' '!strip')

source=("https://github.com/mijocecr/clean-util/releases/download/clean-util_v0.1.0/CLEAN-Util.tar.gz")
sha256sums=('2b565f50a9ec244fa4dfc244ccf455e67e6dda7e07d3d081b19524345ae7756f')

package() {
  install -d "$pkgdir/usr/lib/clean-util"

  # Copy the self-contained build, excluding the source archive and the files
  # that are installed into the system directories below.
  find "$srcdir" -mindepth 1 -maxdepth 1 \
    ! -name '*.tar.gz' \
    ! -name 'clean-util.desktop' ! -name 'clean-util.png' \
    -exec cp -r {} "$pkgdir/usr/lib/clean-util/" \;

  chmod +x "$pkgdir/usr/lib/clean-util/CLEAN-Util"

  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/clean-util/CLEAN-Util "$pkgdir/usr/bin/clean-util"

  install -Dm644 "$srcdir/clean-util.desktop" "$pkgdir/usr/share/applications/clean-util.desktop"
  install -Dm644 "$srcdir/clean-util.png" "$pkgdir/usr/share/pixmaps/clean-util.png"
}
