# Maintainer: Eldeberen <eldeberen@middleearth.fr>
pkgname=cahute
pkgver=0.8
pkgrel=1
pkgdesc="A toolkit to handle communication and file formats related to CASIO calculators"
arch=('x86_64')
url="https://cahuteproject.org"
license=('custom:CeCILL')
depends=('libusb' 'sdl3')
makedepends=('cmake' 'python')
provides=('p7' 'libp7' 'p7screen' 'p7os' 'cahute')
conflicts=('p7' 'p7screen' 'p7os' 'cahute')
replaces=('p7' 'libp7' 'p7screen')
options=(!strip)
install="$pkgname.install"
source=("https://ftp.cahuteproject.org/releases/$pkgname-$pkgver.tar.gz")
b2sums=("da900f2b3216b0b9a79f52e900b628482545bc2475e1fd0afb23d18730cb9dfb37563f2381782a14b3acbd89955bf695eab580e398a9d25dac7030645f1c191c")

prepare() {
  cd "$pkgname-$pkgver"

  # ensure a clean build
  [[ -d build ]] && rm -rf build
  mkdir build
}

build() {
  cmake -B build -S "$pkgname-$pkgver" \
    -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release -DCAHUTE_PIE=ON
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build --strip

  install -Dm644 "$pkgname-$pkgver/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

