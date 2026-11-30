# Maintainer: ReindeerFlotilla <clu@eeviac>

pkgname=orbit-hdl
_pkgname=orbit
pkgver=0.29.3
pkgrel=1
epoch=
pkgdesc="Orbit is a package manager and build system for VHDL, Verilog, and SystemVerilog."
arch=('x86_64')
url="https://github.com/chaseruskin/orbit/"
license=('GPL-3.0-or-later')
groups=()
depends=('curl' 'libgcc' 'glibc')
makedepends=('cargo')
checkdepends=()
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=('!lto' '!debug')
source=(https://github.com/chaseruskin/${_pkgname}/releases/download/${pkgver}/${_pkgname}-${pkgver}-source.tar.gz)
sha256sums=('8e4b7e8cc3b3a6672be8e9765aacb1e18e335533f6d52a87e9cc147c72fd4be0')


build() {
  cd ${srcdir}/${_pkgname}-${pkgver}
  cargo build --release
}

package() {
  cd ${srcdir}/${_pkgname}-${pkgver}
  mkdir -p ${pkgdir}/usr/bin
  install -Dm755 target/release/${_pkgname} ${pkgdir}/usr/bin
}

