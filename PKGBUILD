# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-system-bin
pkgver=r137.gb5b730e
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
source=('https://github.com/vcoscrato/speshell/releases/download/r137.gb5b730e/speshell-system-r137.gb5b730e-x86_64.tar.zst')
sha256sums=('0ca199ea889aebe28cfd304bb99c7af431116c4db9cf20f4d97cc1977709f830')

package() {
  cp -a usr "$pkgdir/"
}
