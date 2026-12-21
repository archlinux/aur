# Maintainer: Michael Schubert <mschu.dev at gmail> github.com/mschubert/PKGBUILDs
# Contributor: Mick Elliot <micke at sfu dot ca>
pkgname=ncbi-toolkit
pkgver=30.10.0
pkgrel=1
pkgdesc="Applications, scripts and C++ libraries for the analysis of biological data"
arch=('x86_64')
url="https://github.com/ncbi/ncbi-cxx-toolkit-public"
license=('custom')
depends=('python' 'sqlite' 'lzo' 'libtiff' 'giflib' 'libxpm'
         'mariadb-libs' 'libpng' 'libxml2' 'libxslt'
         'curl' 'openssl' 'zlib' 'bzip2' 'zstd')
optdepends=('wxwidgets-gtk3' 'fcgi')
makedepends=('autoconf' 'cpio' 'git' 'cmake')
provides=('blast+-bin')
conflicts=('blast+-bin')
source=($pkgname-$pkgver.tar.gz::$url/archive/refs/tags/release/$pkgver.tar.gz
        LICENSE)
sha256sums=('569a7ec8236f895ed2e40bf40077876b554118e7e957fd0fec1b1c39a6770bb6'
            '528acb17fe080dc606ce2078ebb946f10772a951ec7dc0910aeb6292543d8dd4')

build() {
  # https://ncbi.github.io/cxx-toolkit/pages/ch_config#ch_config.UNIX
  FLAGS="\
    --without-debug \
    --with-bin-release \
    --with-dll \
    --without-static \
    --with-optimization \
    --with-autodep \
    --with-64 \
    --with-mt \
    --prefix=/usr \
    --with-build-root=$srcdir/build \
    --without-bdb \
    --without-internal \
    --without-boost" # current version in repo not compatible

  cd ncbi-cxx-toolkit-public-release-$pkgver
#  rm -f "$srcdir"/build/inc/ncbiconf_unix.h # in case of previous build
  ./configure $FLAGS
  make
}

package() {
  cd ncbi-cxx-toolkit-public-release-$pkgver
  make prefix="$pkgdir"/usr libdir="$pkgdir"/usr/lib install
  find "$pkgdir"/usr/bin -name "*test*" -delete
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
