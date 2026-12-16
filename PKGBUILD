# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r70.g5ca4762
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
source=('https://github.com/vcoscrato/speshell/releases/download/r70.g5ca4762/speshell-system-r70.g5ca4762-x86_64.tar.zst')
sha256sums=('cf7ab1be696d693d2acb94caa9b47eca9ecdf1cfb103a6423b79d48ec2556861')

package() {
  cp -a usr "$pkgdir/"
}
