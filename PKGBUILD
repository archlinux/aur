# Maintainer: Vitaliy VVS Star <vitaliy <dot> star <at> Gmail-DOT-Com>

pkgname=dpi-checkers-bin
pkgver=0.15.0
pkgrel=1
pkgdesc="Checkers to test your internet provider for censorship"
arch=('x86_64' 'aarch64')
url="https://github.com/hyperion-cs/dpi-checkers"
license=('Apache-2.0')
provides=('dpi-checkers')
conflicts=('dpi-checkers')
options=('!strip')

source_x86_64=("https://github.com/hyperion-cs/dpi-checkers/releases/download/dpich-v${pkgver}/dpich-v${pkgver}-linux-amd64.zip")
source_aarch64=("https://github.com/hyperion-cs/dpi-checkers/releases/download/dpich-v${pkgver}/dpich-v${pkgver}-linux-arm64.zip")

sha256sums_x86_64=('37aaed7d49e24a980f87f16b27f4fcedd73dbcfc0bee1f335cc30c93597dea0e')
sha256sums_aarch64=('d0f918c59ba7653edcc8b97e3abcd755348ec99dff862f5698749b76a25e114e')

package() {
    install -Dm755 "${srcdir}/dpich" "${pkgdir}/usr/bin/dpich"
}
