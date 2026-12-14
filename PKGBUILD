# Maintainer: jabla <jabla3000@duck.com>

pkgname=arch-recovery
pkgver=0.2.1
pkgrel=1
pkgdesc='Recovery boot entry: boot Btrfs snapshots, roll back to one or chroot into the system'
arch=(any)
url='https://github.com/jabla/arch-recovery'
license=(GPL-3.0-or-later)
depends=(
  attr
  bash
  btrfs-progs
  coreutils
  cryptsetup
  dbus
  diffutils
  efibootmgr
  findutils
  fontconfig
  fzf
  gawk
  glibc
  grep
  jq
  kbd
  kexec-tools
  kmod
  kmscon
  'mkinitcpio>=42'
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
makedepends=(git scdoc)
optdepends=(
  'libnotify: offer the rollback in a notification after booting a snapshot'
  'sbctl: signing for Secure Boot'
)
source=("git+https://github.com/jabla/arch-recovery.git#tag=v$pkgver")
sha256sums=('9f7b8eee2fbbd9b0dbf04e15547923e887b39ed043a8dbad3a4529e74c43fabe')

build() {
  cd "$pkgname"
  make
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" install
}
