# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Giovanni Scafora <giovanni@archlinux.org>
# Contributor: Tom Newsom <Jeepster@gmx.co.uk>

pkgname=normalize
pkgver=0.7.7
pkgrel=10
pkgdesc="A tool for adjusting the volume of WAV files to a standard level"
arch=('x86_64')
url="http://normalize.nongnu.org"
license=('GPL-2.0-or-later')
depends=('audiofile' 'libmad' 'vorbis-tools' 'lame' 'flac' 'mpg123')
makedepends=('pkg-config' 'intltool')
source=("https://download.savannah.gnu.org/releases/${pkgname}/${pkgname}-${pkgver}.tar.bz2"
        'normalize-0.7.7-audiofile-pkgconfig.patch'
        'normalize-0.7.7-m4.patch')
sha256sums=('ef9d8558515cc942518981d3db8fa2490fba6d6b5b74e0a3b75336fbc66c6bd8'
            'cb39b0b0ddcdac6b87fc1329307f7c8f2c15fc2d6718823b6d8d46ab1a0b84b8'
            '0880c7d91afcae26a26358494c33c5d1a6296ef4022e47c754c55820ae971100')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  patch -Np1 -i "${srcdir}/normalize-0.7.7-audiofile-pkgconfig.patch"
  patch -Np0 -i "${srcdir}/normalize-0.7.7-m4.patch"

  touch AUTHORS NEWS ChangeLog
  #libtoolize --force --copy
  #aclocal -I m4
  autoreconf -fiv
  #automake --add-missing
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  ./configure --prefix=/usr \
              --mandir=/usr/share/man \
              --with-audiofile \
              --with-mad
  
  make CFLAGS="${CFLAGS} -std=gnu89 -Wno-implicit-function-declaration -Wno-builtin-declaration-mismatch"
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  make DESTDIR="${pkgdir}" install
}

