# Maintainer: Thomas Jost <schnouki@schnouki.net>
pkgname=jabridge
pkgver=1.10.5
pkgrel=1
pkgdesc="Control Jabra headsets and dongles on Linux. Change settings, manage sound and update supported firmware."
arch=('x86_64' 'armv7h')
url="https://github.com/Watchdog0x/jabridge"
license=('Apache-2.0')
depends=()
makedepends=('go')
source=("https://github.com/Watchdog0x/jabridge/releases/download/v${pkgver}/jabridge_${pkgver}_source.tar.gz")
sha256sums=('5cd7d0fa67f4db897a8b6a576d0cf0148b4b5446e1ebf304d2844637c91d2bfd')
b2sums=('bd81545eb3a2866dba05c92ddb8486235c945855a06b34fe529e8e2742b46e7b9092ce718d56d7921d669df1415fd2a14709c3ed1f065394ce1f4a927f7cd699')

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
