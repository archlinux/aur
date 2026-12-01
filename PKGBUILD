# Maintainer: jabla <jabla3000@duck.com>
# Packaging repository and issues: https://github.com/jabla/cachyos-recovery-arch

pkgname=cachyos-recovery
pkgver=2026.11.29
pkgrel=1
pkgdesc='Arch Linux Recovery: boot, roll back or chroot into Btrfs snapshots'
arch=(x86_64)
url='https://github.com/CachyOS/cachyos-recovery'
license=(GPL-3.0-or-later)
depends=(
  attr
  bash
  btrfs-progs
  coreutils
  cryptsetup
  dbus
  diffutils
  findutils
  fontconfig
  fzf
  gawk
  glibc
  grep
  kbd
  kexec-tools
  kmod
  kmscon
  mkinitcpio
  ncurses
  pacman
  pango
  sed
  systemd
  systemd-ukify
  ttf-dejavu
  util-linux
  xkeyboard-config
)
optdepends=(
  'efibootmgr: UEFI boot entry for the recovery'
  'libnotify: rollback notification in a booted snapshot'
  'sbctl: signing for Secure Boot'
)
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz"
  0001-cachyos-recovery-Support-systemd-boot-without-sdboot-manage.patch
  0002-cachyos-recovery-installer-Detect-ESP-partition-without-fstab-entry.patch
  0003-hooks-overlayfs-Remove-pacman-lock-in-booted-snapshot.patch
  0004-hooks-overlayfs-Keep-ESP-read-only-in-booted-snapshot.patch
  0005-cachyos-recovery-List-only-snapshots-with-kernels-in-picker.patch
  0006-cachyos-recovery-Mount-file-systems-from-fstab-in-chroot.patch
  0007-cachyos-recovery-Boot-snapshot-with-its-own-kernel-parameters.patch
  0008a-cachyos-recovery-Mount-restored-root-after-rollback-from-menu.patch
  0008b-cachyos-recovery-Show-snapshot-and-log-in-rollback-dialogs.patch
  0008c-cachyos-recovery-Warn-when-snapshot-lacks-recovery-package.patch
  0009b-cachyos-recovery-installer-Take-image-path-from-environment.patch
  0009c-cachyos-recovery-installer-Do-nothing-in-booted-snapshot.patch
  0009d-cachyos-recovery-installer-Choose-removal-by-firmware-type.patch
  0010-cachyos-recovery-Create-missing-parent-directories-of-nested-subvolumes.patch
  0011-Name-the-recovery-Arch-Linux.patch
  0012-cachyos-recovery-Check-that-the-ESP-is-writable-before-rollback.patch
  0013-cachyos-recovery-bootstrap-Do-not-promise-an-emergency-shell.patch
  0014-cachyos-recovery-notifier-Start-xfce4-terminal-with-x.patch
  cachyos-recovery-build
  initcpio-install
  mkinitcpio.conf
  90-cachyos-recovery-build.hook
  96-cachyos-recovery-clean.hook
  cachyos-recovery.tmpfiles
)
sha256sums=(
  '1adec6f9589868681f27091cde75965e1093f672ed0713e10b26b600c3f6487c'
  '15e5fa6b07a714cc615e62f0a81cee09806efb8eb657cfde2bfad319567c9323'
  '71f8d60a8eb6d3d5e6e7a8eee5b63509c2cbd7bc3dc31d2091d2a12031e067c6'
  '2365284ac62a9da4192d23df207d4a39acbe30c5539239e69bb9fe59a49d0e75'
  '39c0a38c4234a847ba4ff4fa0e0d6eb189131d017a3be7589fc0c6f395e1bcee'
  '9b1dd35d5b4ca206d7dddf308a6a0cdc38224cf695f4d7c65d789dbbf3ae19af'
  '0c924a366d198f0b372dcf39767fae81c2b363e3d96683cce43b1f18ff5f34ec'
  'bb7a68bb8dfa09013efd9cde66447dc2370115f5f8d98203061cdd612f2ec5ac'
  '0a798fe1580980b76013f6c80087917ce23ce8710bda284d4746d14750becb53'
  '31e688a33b0ce55d4e6ac5b7e63ee0425d4d251b08d9d420e497ca192375647e'
  'd597c181892c86ff8a74853a40cf578bed24406870e5a4789b5e44883b3ddc23'
  'af6fa384454b2484a5519c602b4b7eb1dc36c28cb25e818d3fac4db842d46775'
  '9fbf7d42aaf55d09d7720c5147c4d2ad074c2216a02f743297999629af1ff5cd'
  '0e54750866aaf252da1d32cfc8e1d150093f64259e7ac6ff79ae59e970f65d1c'
  '4e9e7fd07376f78681299ea7d08f2e7c907df357441f3aab04d4bb90382217b7'
  '99d87cf7e8f0e7708eef4f7adae1830f33e87e6daaffa182d2c9ef8ea83a1f59'
  '87a0a3b93efa3b5faf2d9b60796a19d235f4dc2693c056778b8d4e95c6eb44d0'
  '80161f2d2695d8622d2f7cbfa4ffbd0abaadc0ae5db015a7f4cf225fe118f659'
  'bf517ead1b80d1727436b43152133249ade978f6abc17befefa98864b1d692e1'
  'cc20a8e191aa8ac68816570d6118da6aa1eb5aea2a9d6022227e46f46632a69c'
  '1559cd5755cfe92fa5d2a6a521813e1046542d6d056e4d8b8535711f6ceb200d'
  '1af15ed4434c91b1dee42e6ca812f190224a5955f541e461b1a7bab1e0eee2a3'
  '488eec974a31f671068948ce6fcc8453b885e9d2f5a3c6dd60ff6034628245d6'
  'c67987f9d31d8abe3aff3cea0d5e2a74a5e206097b6a247ce08cce9cd0ae2e88'
  '8874ceb27ab93b781234d9eec887b6e2574e0aebadd75bc9be17416ecf4a5517'
)

prepare() {
  cd $pkgname-$pkgver
  local src
  for src in "${source[@]}"; do
    src=${src%%::*}
    src=${src##*/}
    [[ $src == *.patch ]] || continue
    echo "Applying patch $src..."
    patch -Np1 < "../$src"
  done
}

package() {
  local lib="$pkgdir/usr/lib/cachyos-recovery"

  cd $pkgname-$pkgver
  # Files of upstream's image, copied into the recovery image at these paths
  install -d "$lib/image"
  cp -a --no-preserve=ownership mkosi.extra/. "$lib/image/"
  install -Dm755 package/cachyos-recovery-installer -t "$pkgdir/usr/share/libalpm/scripts/"
  install -Dm644 package/95-recovery-remove.hook -t "$pkgdir/usr/share/libalpm/hooks/"

  cd "$srcdir"
  install -Dm755 cachyos-recovery-build -t "$lib/"
  install -Dm644 mkinitcpio.conf -t "$lib/"
  install -Dm644 initcpio-install "$lib/initcpio/install/cachyos-recovery"
  install -Dm644 90-cachyos-recovery-build.hook 96-cachyos-recovery-clean.hook \
    -t "$pkgdir/usr/share/libalpm/hooks/"
  install -Dm644 cachyos-recovery.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"
}
