# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r113.gc47608e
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
source=('https://github.com/vcoscrato/speshell/releases/download/r113.gc47608e/speshell-system-r113.gc47608e-x86_64.tar.zst')
sha256sums=('0e30e725355c8b5e5cd84c91860911bc0d636618999203310fcc514f6b06e01e')

package() {
  cp -a usr "$pkgdir/"
}
