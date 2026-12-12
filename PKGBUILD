# Maintainer: Francesco Pira <dev at fpira dot com>

pkgname=checkhealth-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Check your toolbelt, or your AI agent's sandbox, for necessary tools"
url="https://github.com/pirafrank/checkhealth"
license=('MIT')
provides=('checkhealth')
conflicts=('checkhealth')

# List ALL Arch-compatible architectures you support
arch=('x86_64' 'aarch64')

# Dynamic source URL selection based on the build architecture
source_x86_64=("${url}/releases/download/v${pkgver}/checkhealth-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('a0276f716758f4e5786434b87d3dba7a7df582d9d0d1f22aa574aca6383b5feb')

source_aarch64=("${url}/releases/download/v${pkgver}/checkhealth-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('c2afe618e150445ba9752eea9a8cbeec9fb9fd3707b2795bae66caf490340e15')

package() {
    install -Dm755 "${srcdir}/checkhealth" "${pkgdir}/usr/bin/checkhealth"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}