pkgname=iscsi-util-bin
pkgver=5.2.4
pkgrel=1
pkgdesc="GUI and CLI for managing iSCSI targets, sessions and CHAP."
arch=('x86_64')
license=('MIT')
provides=('iscsi-util')
conflicts=('iscsi-util')
url="https://github.com/mijocecr/iscsi-util"

depends=(
  'open-iscsi'     # iscsid + iscsiadm
  'libnotify'      # desktop notifications
  'gptfdisk'       # sgdisk
  'util-linux'     # mount, umount, lsblk, blkid
  'e2fsprogs'      # mkfs.ext4
  'xfsprogs'       # mkfs.xfs
  'btrfs-progs'    # mkfs.btrfs
  'f2fs-tools'     # mkfs.f2fs
  'ntfs-3g'        # mkfs.ntfs
  'exfatprogs'     # mkfs.exfat
  'systemd'        # services
  'cifs-utils'     # SMB mounts
)

options=('!debug' '!strip')

source=("https://github.com/mijocecr/iscsi-util/releases/download/iscsi-util_v5.2.4/ISCSI-Util.tar.gz")
sha256sums=('82309b4e9840541ad921a832d51e4802f222b5cd6c7aef967b0de6e1d96938bd')

package() {
  install -d "$pkgdir/usr/lib/iscsi-util"
  cp -r "$srcdir"/* "$pkgdir/usr/lib/iscsi-util/"

  # Make the main binary executable
  chmod +x "$pkgdir/usr/lib/iscsi-util/ISCSI-Util"

  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/iscsi-util/ISCSI-Util "$pkgdir/usr/bin/iscsi-util"

  install -Dm644 "$srcdir/iscsi-util.desktop" "$pkgdir/usr/share/applications/iscsi-util.desktop"
  install -Dm644 "$srcdir/iscsi-util.png" "$pkgdir/usr/share/pixmaps/iscsi-util.png"
}
