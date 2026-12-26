# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r107.g5b2881b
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
source=('https://github.com/vcoscrato/speshell/releases/download/r107.g5b2881b/speshell-system-r107.g5b2881b-x86_64.tar.zst')
sha256sums=('9dff6c12b7ce67d45788da007a1732b0d43bcc5207cdbaa201f4732c41e13e86')

package() {
  cp -a usr "$pkgdir/"
}
