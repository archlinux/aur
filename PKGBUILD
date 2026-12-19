# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mboxgrep
pkgver=0.7.13
pkgrel=1
pkgdesc="Search mbox, MH and Maildir mailboxes with regular expressions"
arch=('x86_64' 'aarch64')
url="https://mboxgrep.org/"
license=('GPL-2.0-or-later')
depends=('bzip2' 'glibc' 'pcre2' 'zlib')
makedepends=('git' 'texinfo')
source=("git+https://git.datatipp.se/dspiljar/mboxgrep.git#tag=${pkgver}"
        "pcre2-8bit.patch")
sha256sums=('aeb1c243827bfa1106221401231557be25f6bad40de1cc743925575217ba16c3'
            '368a0896526e0e71a8e71cb79cc662016716dc1d939409c6ddc9f070d6b48ae1')

prepare() {
  cd "${pkgname}"
  patch -Np1 -i ../pcre2-8bit.patch
  autoreconf -fi
}

build() {
  cd "${pkgname}"
  ./configure --prefix=/usr --mandir=/usr/share/man --infodir=/usr/share/info
  make
}

package() {
  cd "${pkgname}"
  make DESTDIR="${pkgdir}" install
  install -Dm644 README.md NEWS.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
