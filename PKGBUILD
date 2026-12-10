# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgbase=jigit
pkgname=('jigit' 'libjte')
pkgver=1.22
pkgrel=1
pkgdesc="Tools for working with jigdo files and the Jigdo Template Export library"
arch=('x86_64' 'aarch64')
url="https://www.einval.com/~steve/software/JTE/"
license=('GPL-2.0-or-later' 'LGPL-2.1-or-later')
makedepends=('bzip2' 'zlib' 'bash' 'perl')
source=("https://www.einval.com/~steve/software/JTE/download/${pkgbase}-${pkgver}.tar.xz")
sha256sums=('8a1da3fb7b817174c6c19d71ede19a4b8d0ae433fc5e967d33abf74b545f9954')

prepare() {
  cd "${pkgbase}-${pkgver}"
  # The tools reuse libjte's checksum objects, which libtool leaves in libjte/.libs.
  sed -i 's|libjte/libjte_libjte_la-|libjte/.libs/libjte_libjte_la-|g' Makefile
}

build() {
  cd "${pkgbase}-${pkgver}/libjte"
  ./configure --prefix=/usr --disable-static
  make
  cd ..
  make
}

package_jigit() {
  pkgdesc="Tools for working with jigdo files"
  license=('GPL-2.0-or-later')
  depends=('glibc' 'bash' 'perl' 'bzip2' 'zlib')
  cd "${pkgbase}-${pkgver}"
  install -Dm755 -t "${pkgdir}/usr/bin" jigdump jigit-mkimage jigsum jigsum-sha256 parallel-sums jigit mkjigsnap
  install -Dm644 -t "${pkgdir}/usr/share/man/man1" jigdump.1 jigit-mkimage.1 jigit.1 jigsum.1 jigsum-sha256.1 parallel-sums.1
  install -Dm644 -t "${pkgdir}/usr/share/man/man8" mkjigsnap.8
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" README ChangeLog
}

package_libjte() {
  pkgdesc="Jigdo Template Export library, used by disc image tools to write jigdo files"
  license=('LGPL-2.1-or-later')
  depends=('glibc' 'bzip2' 'zlib')
  provides=('libjte.so')
  cd "${pkgbase}-${pkgver}/libjte"
  make DESTDIR="${pkgdir}" install
  rm -f "${pkgdir}"/usr/lib/libjte.la
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" COPYRIGHT ChangeLog
}
