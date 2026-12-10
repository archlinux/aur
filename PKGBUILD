# Maintainer: Thomas Jost <schnouki@schnouki.net>
pkgname=jabridge
pkgver=1.10.2
pkgrel=1
pkgdesc="Control Jabra headsets and dongles on Linux. Change settings, manage sound and update supported firmware."
arch=('x86_64' 'armv7h')
url="https://github.com/Watchdog0x/jabridge"
license=('Apache-2.0')
depends=()
makedepends=('go')
source=("https://github.com/Watchdog0x/jabridge/releases/download/v${pkgver}/jabridge_${pkgver}_source.tar.gz")
sha256sums=('6a76d37d93d1f8b776f23b8cf86c9e8e790913525a1b6ed8ce9dcdf136501fca')
b2sums=('eb9bf059fa28a75c4584e1967938def2356758f577ccc522fe68c5acc3984f68fc19f87ed31f3a4df34b795f560c29d0056a74b8691050c7f68ab40ff724651c')

prepare() {
  cd "$srcdir/${pkgname}_${pkgver}_source"
  export GOPATH="${srcdir}"
  go mod download -modcacherw

  # Makefile: install shouldn't depend on build
  sed -i 's/^install:.*/install:/' Makefile
}

build() {
  cd "$srcdir/${pkgname}_${pkgver}_source"
  export GOPATH="${srcdir}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  local buildinfo=github.com/Watchdog0x/jabridge/internal/buildinfo
  make LDFLAGS="-X ${buildinfo}.Version=${pkgver} -X ${buildinfo}.SelfUpdate=disabled -X ${buildinfo}.Setup=disabled" build
}

package() {
  cd "$srcdir/${pkgname}_${pkgver}_source"
  make DESTDIR="$pkgdir" PREFIX="/usr" install
}
