# Maintainer: Kainoa Kanter <kainoa@t1c.dev>

pkgname=rive-cli-bin
pkgver=1.16.0
pkgrel=1
pkgdesc='Command-line tools for creating, previewing, and publishing Rive graphics'
arch=('x86_64')
url='https://rive.app/'
license=('LicenseRef-unknown')
depends=(
  'glibc'
  'libgcc'
  'libstdc++'
  'zlib'
  'libglvnd'
  'libx11'
  'wayland'
  'libxkbcommon'
)
optdepends=('xdg-utils: open browser links for authentication')
provides=("rive-cli=${pkgver}")
conflicts=('rive-cli')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}-linux-x64.tar.gz::https://releases.rive.app/cli/v${pkgver}/rive-linux-x64.tar.gz")
sha256sums=('5a8746d5aadbeebfca98d5bf78bd49e4ebfce8aea5b766171af5e2c9c33f5169')

package() {
  cd "${srcdir}"

  # Rive looks for docs/ and samples/ beside its executable.
  install -Dm755 rive "${pkgdir}/opt/rive-cli/rive"
  cp -a docs samples "${pkgdir}/opt/rive-cli/"

  install -d "${pkgdir}/usr/bin"
  ln -s /opt/rive-cli/rive "${pkgdir}/usr/bin/rive"
}
