# Maintainer: jabla <jabla3000@duck.com>

pkgname=arch-recovery
pkgver=0.1.0
pkgrel=1
pkgdesc='Recovery boot entry: boot or roll back to Btrfs snapshots, or chroot into the system'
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
makedepends=(git scdoc)
optdepends=(
  'libnotify: offer the rollback in a notification after booting a snapshot'
  'sbctl: signing for Secure Boot'
)
source=("git+https://github.com/jabla/arch-recovery.git#tag=v$pkgver")
sha256sums=('b0c65ce35cfbb295beda4b17e0e16d91fe79f1559a92d5c2db5d14424ab9109c')

build() {
  cd "$pkgname"
  make
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" install
}
