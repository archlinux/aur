# Maintainer:  Andrew O'Neill <andrew at haunted dot sh>
# Contributor: Andrew Sun <adsun701 at gmail dot com>
# Contributor: Xavier Devlamynck <magicrhesus at ouranos dot be>

pkgname=sipgrep
pkgver=3.0.3
pkgrel=1
pkgdesc='Capture, display and troubleshoot SIP signaling over IP networks'
arch=('x86_64')
url="https://github.com/sipcapture/${pkgname}"
license=('GPL-3.0-or-later')
makedepends=("go")
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${pkgver}.tar.gz")
sha256sums=('a366a940f3788161213c725b3bc0d1b72c77e17253553c18d048ca9877cb4398')

prepare() {
  cd "${pkgname}-${pkgver}"

  export GOPATH="${srcdir}"

  go mod download -modcacherw
}

build() {
  cd "${pkgname}-${pkgver}"

  export GOPATH="${srcdir}"
  export GOFLAGS="-buildmode=pie -mod=readonly -modcacherw"

  make COMMIT="v${pkgver}"
}

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm755 sipgrep "${pkgdir}/usr/bin/sipgrep"
  install -Dm644 docs/sipgrep.1 "${pkgdir}/usr/share/man/man1/sipgrep.1"
}
