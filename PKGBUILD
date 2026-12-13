# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Mia <46620osu gmail com>
# Contributor: carstene1ns <arch carsten-teibes de> - http://git.io/ctPKG
# Contributor: Jaume <jaume@delclos.com>

_name=rgbds
pkgname="${_name}-git"
pkgver=1.0.4.r113.g86d50615
pkgrel=1
pkgdesc="Rednex Game Boy Development System (development version)"
arch=('i686' 'x86_64')
url="https://github.com/gbdev/${_name}"
license=('MIT')
provides=("${_name}")
conflicts=("${_name}")
makedepends=('git' 'cmake' 'ninja')
depends=('libpng')

source=($pkgname::"git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname}"
  git describe --long --tags | sed 's/^v//;s/-/.r/;s/-/./g'
}

build() {
  cd "${pkgname}"

  cmake -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  ninja -C build
}

package() {
  cd "${pkgname}"

  DESTDIR="${pkgdir}" ninja -C build install
  rm -rf "${pkgdir}"/build

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  install -dm755 "${pkgdir}/usr/share/zsh/site-functions"
  find contrib/zsh_compl -type f \
    -exec install -Dm644 {} "${pkgdir}/usr/share/zsh/site-functions/" \;
}

