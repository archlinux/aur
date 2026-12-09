# Maintainer: John Mylchreest <jmylchreest@gmail.com>
pkgname=colophon-bin
pkgver=0.0.39
pkgrel=1
pkgdesc="Themed Markdown static-site generator with pluggable publishers (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/jmylchreest/colophon"
license=('Apache-2.0')
provides=('colophon')
conflicts=('colophon')

_url="https://github.com/jmylchreest/colophon"
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/jmylchreest/colophon/v${pkgver}/LICENSE")
source_x86_64=("colophon-${pkgver}-x86_64.tar.gz::${_url}/releases/download/v${pkgver}/colophon_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("colophon-${pkgver}-aarch64.tar.gz::${_url}/releases/download/v${pkgver}/colophon_${pkgver}_linux_arm64.tar.gz")

sha256sums=('25066970ea0a1dc0f4a791b97ed2e5025450031637d0e9621c03d1bb3048929c')
sha256sums_x86_64=('9a6b4d3a63dc9113ad64ddde4ba9fe5e92db4a19333261d65d216c1a63e0cc00')
sha256sums_aarch64=('8561a7a3f4b45892ed070d73228924eb6206faf3fac190f657351236fae284a1')

package() {
    install -Dm755 "${srcdir}/colophon" "${pkgdir}/usr/bin/colophon"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
