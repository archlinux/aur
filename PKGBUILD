# Maintainer: icyleaf <icyleaf.cn at gmail dot com>

pkgname=omawarden-bin
pkgver=0.21.0
pkgrel=1
pkgdesc="High-performance Bitwarden CLI and resident daemon (Designed for Omarchy)"
arch=('x86_64' 'aarch64')
url="https://github.com/omawarden/omawarden"
license=('MIT')
depends=('libsecret' 'wl-clipboard')
optdepends=('libfido2: WebAuthn / Passkey / FIDO2 security key support')
provides=('omawarden')
conflicts=('omawarden')
install='omawarden-policy.install'
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/omawarden/omawarden/releases/download/omawarden-0.21.0/omawarden-0.21.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('6e77138e46fa38b8ac9fe5047800ddd6fae068080282a0a717f476dddb6797d9')
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/omawarden/omawarden/releases/download/omawarden-0.21.0/omawarden-0.21.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('50237e6f984d14b6ede9064c523545069ed15024816544c3245647ff9aab5dc2')
source=("omawarden-policy.install")
sha256sums=('SKIP')

package() {
    install -Dm755 "${srcdir}"/omawarden-*/omawarden "${pkgdir}/usr/bin/omawarden"
    install -Dm644 "${srcdir}"/omawarden-*/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}"/omawarden-*/org.omarchy.plugin.icyleaf.omarchy-bitwarden.policy "${pkgdir}/usr/share/polkit-1/actions/org.omarchy.plugin.icyleaf.omarchy-bitwarden.policy"
}
