# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cstream
pkgver=4.0.0
pkgrel=1
pkgdesc="General-purpose stream-handling tool like dd, with bandwidth limiting and reporting"
arch=('x86_64' 'aarch64')
url="https://www.cons.org/cracauer/cstream.html"
license=('MIT')
depends=('glibc')
source=("https://www.cons.org/cracauer/download/${pkgname}-${pkgver}.tar.gz")
sha256sums=('6bc06d7c4386fb98d3a91713434c315d9e6d425c91c886281beaa254c0e096e3')

build() {
  cd "${pkgname}-${pkgver}"
  # JACK output is detected automatically; keep the build the same with or without it installed.
  ac_cv_lib_jack_jack_client_open=no ./configure --prefix=/usr
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" install
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" README CHANGES
  install -Dm644 COPYRIGHT "${pkgdir}/usr/share/licenses/${pkgname}/COPYRIGHT"
}
