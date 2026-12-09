# Maintainer: Frederik Schwan <freswa at archlinux dot org>
# Contributor: Olaf Bauer <hydro@freenet.de>

pkgname=makemkv-cli
pkgver=2.1.0
pkgrel=1
pkgdesc='DVD and Blu-ray to MKV converter and network streamer - CLI only'
arch=('i686' 'x86_64')
url='https://www.makemkv.com'
license=('LGPL' 'MPL' 'custom')
depends=(
  ffmpeg
  java-runtime
  openssl
  zlib
)
makedepends=(
  'less'
)
provides=('makemkv')
conflicts=('makemkv')
install=makemkv.install
source=(
  "${url}/download/makemkv-bin-${pkgver}.tar.gz"
  "${url}/download/makemkv-oss-${pkgver}.tar.gz"
  makemkvcon.1
  ffmpeg9.patch
)
b2sums=('9e5c9b3a2c5b2e57df08be9674569b82811b870218e1aa23256754d0fa17e18b57cbb3f344342e4943dfabcd5343d14e0925a441a23e685713f38df755c96bb9'
        'f98e0d4fcac2dd66c3bfc7421301bbfb11f7a6333a7c48498a6d659704074cde59c47f5768833f8b1cd1f3ccc05480f8a7e33c8936635a0491cb9f761abf2f83'
        'a318361982271bee3db2fa6f3e2b51afd7fe35f3dcb821c24bc21f8189be74cf9093559dbf9689eedd458226b30ddf59333af10ef509dc850331639b9035be39'
        'd35f702b1a46ca8093aabc29a45bad994c43312ddacc32337d4c86cf99f1b686c4e3fc50a70dcae2eda63cbb639a33537442b3bc65906ea9adf0f612c58d364e')

prepare() {
  cd makemkv-oss-${pkgver}
  patch -Np1 < ../ffmpeg9.patch
}

build() {
  cd makemkv-oss-${pkgver}
  CFLAGS="$CFLAGS -std=c++11" CC=gcc CXX=g++ ./configure --prefix=/usr --disable-gui
  make
}

package() {
  cd makemkv-oss-${pkgver}
  make DESTDIR="${pkgdir}" install

  cd "${srcdir}"/makemkv-bin-${pkgver}
  make DESTDIR="${pkgdir}" install

  install -Dm644 src/eula_en_linux.txt "${pkgdir}"/usr/share/licenses/${pkgname}/eula_en_linux.txt

  cd "${srcdir}"
  install -Dm644 -t "${pkgdir}"/usr/share/man/man1/ makemkvcon.1
}
