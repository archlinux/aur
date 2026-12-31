# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r146.g6422906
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
source=('https://github.com/vcoscrato/speshell/releases/download/r146.g6422906/speshell-system-r146.g6422906-x86_64.tar.zst')
sha256sums=('5abb78b576d3bc2a55dcacff384a8362418a443c6d8579f69eb653fc7bfa646b')

package() {
  cp -a usr "$pkgdir/"
}
