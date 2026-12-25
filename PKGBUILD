# Maintainer: Antony Kellermann <antony@aokellermann.dev>

pkgname=sway-scratch
pkgver=0.2.2
pkgrel=1
pkgdesc='Automatically starting named scratchpads for sway'
arch=('x86_64')
url='https://github.com/aokellermann/sway-scratch'
license=('MIT')
depends=(glibc libgcc)
makedepends=(cargo)
optdepends=('sway: sway support'
            'i3-wm: i3 support')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
b2sums=('c5587ba74d5edf9651ad8548f1325672f0ee2d1a7caef521d508f594dcd81571dd250e937d0e829b234fad51380f0c1e5816924f751e42ed32067cf69a1d9943')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo build --release --locked
  DESTDIR=target/release cargo docs
}

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}/target/release/${pkgname}" -t "${pkgdir}"/usr/bin/
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}/LICENSE" -t "${pkgdir}"/usr/share/licenses/${pkgname}/
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}/target/release/${pkgname}.1" -t "${pkgdir}"/usr/share/man/man1/
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}/target/release/${pkgname}-show.1" -t "${pkgdir}"/usr/share/man/man1/
}
