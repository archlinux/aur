pkgname=raid-util-bin
pkgver=3.0.5
pkgrel=1
pkgdesc="GUI and CLI for managing Linux software RAID (mdadm)."
arch=('x86_64')
license=('MIT')
provides=('raid-util')
conflicts=('raid-util')
url="https://github.com/mijocecr/raid-util"

depends=(
  'mdadm'          # RAID management
  'util-linux'     # lsblk, mount, umount, blkid, sfdisk
  'smartmontools'  # smartctl
  'gptfdisk'       # sgdisk (deep disk cleanup)
)

options=('!debug' '!strip')

source=("https://github.com/mijocecr/raid-util/releases/download/raid-util_v3.0.5/RAID-Util.tar.gz")
sha256sums=('9ce08d5ed1f74eb987b1394655625cf0aad81175321e39fa05680a4a15a60127')

package() {
  install -d "$pkgdir/usr/lib/raid-util"

  # Copy the extracted contents, excluding the source tarball
  find "$srcdir" -maxdepth 1 ! -name "." ! -name "RAID-Util.tar.gz" -exec cp -r {} "$pkgdir/usr/lib/raid-util/" \;

  # Main binary symlink
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/raid-util/RAID-Util "$pkgdir/usr/bin/raid-util"

  # Desktop launcher and icon
  install -Dm644 "$srcdir/raid-util.desktop" "$pkgdir/usr/share/applications/raid-util.desktop"
  install -Dm644 "$srcdir/raid-util.png" "$pkgdir/usr/share/pixmaps/raid-util.png"
}
