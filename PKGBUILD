# Maintainer: Xavier Olive <git@xoolive.org>
pkgname=uplink1030-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Receive and decode Mode S interrogations on 1030 MHz"
arch=('x86_64' 'aarch64')
url="https://github.com/xoolive/uplink1030"
license=('MIT')
provides=('uplink1030')
conflicts=('uplink1030')

source_x86_64=("uplink1030-${pkgver}-x86_64-unknown-linux-gnu.tar.xz::${url}/releases/download/v${pkgver}/uplink1030-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("uplink1030-${pkgver}-aarch64-unknown-linux-gnu.tar.xz::${url}/releases/download/v${pkgver}/uplink1030-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('f98c3a8091dbe18b5cc124b1b0c876f9b76e30851f26d37153c60cf7381eb874')
sha256sums_aarch64=('40302cb83880687fd9ebdf08e78a1f6dbd65b7046c557efa1951a238e5af201e')

package() {
    cd "uplink1030-${CARCH}-unknown-linux-gnu"
    install -Dm755 "uplink1030" "${pkgdir}/usr/bin/uplink1030"
    install -Dm644 "readme.md" "${pkgdir}/usr/share/doc/uplink1030/readme.md"
    install -Dm644 "license.md" "${pkgdir}/usr/share/licenses/${pkgname}/license.md"
}
