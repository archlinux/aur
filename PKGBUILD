# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r60.g5d751ee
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
)
options=('!strip' '!debug')
source=('https://github.com/vcoscrato/speshell/releases/download/r60.g5d751ee/speshell-system-r60.g5d751ee-579047a469378695-x86_64.tar.zst')
sha256sums=('579047a469378695add45596abad0d383af6571773716d3df8bfe7b231e23470')

package() {
  cp -a usr "$pkgdir/"
}
