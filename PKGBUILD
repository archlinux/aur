# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r72.g86b1417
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
source=('https://github.com/vcoscrato/speshell/releases/download/r72.g86b1417/speshell-system-r72.g86b1417-x86_64.tar.zst')
sha256sums=('2200f46a5fd84a1e1b13758bebc30cafe9fbc35c9e4892639b3be90c6670bd82')

package() {
  cp -a usr "$pkgdir/"
}
