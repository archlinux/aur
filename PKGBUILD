# Maintainer: Antonio Prates <hello@aprates.dev>

pkgname=fatscript-fry
pkgver=4.8.0
pkgrel=1
pkgdesc="fry - FatScript Interpreter"
arch=('x86_64' 'aarch64')
url="https://fatscript.org/"
license=('LGPL-3.0-only' 'BSD-2-Clause')
groups=('fatscript')
depends=('curl' 'openssl' 'libffi' 'sdl2_mixer' 'sdl2-compat')
makedepends=('git')
source=("git+https://gitlab.com/fatscript/fry.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
  cd fry
  ./compile.sh
}

check() {
  cd fry
  ./run_tests.sh
}

package() {
  cd fry
  install -Dm755 bin/fry "${pkgdir}/usr/bin/fry"
  install -Dm644 man/fry.1 "${pkgdir}/usr/share/man/man1/fry.1"
  install -Dm644 extras/fat.nanorc "${pkgdir}/usr/share/nano/fat.nanorc"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 src/linenoise/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LINENOISE_LICENSE"
  install -Dm644 src/tre/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/TRE_LICENSE"
}
