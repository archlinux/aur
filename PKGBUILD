# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r135.g7fd5193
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
source=('https://github.com/vcoscrato/speshell/releases/download/r135.g7fd5193/speshell-system-r135.g7fd5193-x86_64.tar.zst')
sha256sums=('df7098f026e4859b9bda9559849266302a473b9d6263e271a09bd65fbf6f0d99')

package() {
  cp -a usr "$pkgdir/"
}
