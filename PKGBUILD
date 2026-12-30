# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r140.g22d90ac
pkgrel=1
pkgdesc="Plan and apply declarative Arch Linux configurations"
url="https://github.com/vcoscrato/speshell"
arch=(
  'x86_64'
)
license=(
  'GPL-3.0-only'
)
provides=(
  'speshell-system'
)
conflicts=(
  'speshell-system'
)
depends=(
  'bash'
  'coreutils'
  'diffutils'
  'gcc-libs'
  'glibc'
  'pacman'
  'shadow'
  'sudo'
  'systemd'
  'tar'
  'zstd'
)
optdepends=(
  'paru: AUR packages (or yay)'
  'git: sharing the configuration between computers'
)
options=('!strip' '!debug')
source=('https://github.com/vcoscrato/speshell/releases/download/r140.g22d90ac/speshell-system-r140.g22d90ac-x86_64.tar.zst')
sha256sums=('746837f3c47425bb871461deb279945f1a6fe0b97dbb2abb424070ea030223b9')

package() {
  cp -a usr "$pkgdir/"
}
