# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r147.g742d4ed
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
source=('https://github.com/vcoscrato/speshell/releases/download/r147.g742d4ed/speshell-system-r147.g742d4ed-x86_64.tar.zst')
sha256sums=('e39089f77be4b28cae8c57169f247122b9f9df7e3280e4318b336fcfa724af1c')

package() {
  cp -a usr "$pkgdir/"
}
