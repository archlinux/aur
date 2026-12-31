# Maintainer: icyleaf <icyleaf.cn at gmail dot com>

pkgname=omawarden-bin
pkgver=0.22.0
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
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/omawarden/omawarden/releases/download/omawarden-0.22.0/omawarden-0.22.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('5c80b3dcf9e9b9dc693b594f6fd79686adb2e5c5d4a062ff0c75be3b5933bc82')
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/omawarden/omawarden/releases/download/omawarden-0.22.0/omawarden-0.22.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('4a996461c981147970202968b3fb9ab7742d05615dbc40bcfdcbd5daa68f9e16')
source=("omawarden-policy.install")
sha256sums=('SKIP')

package() {
    install -Dm755 "${srcdir}"/omawarden-*/omawarden "${pkgdir}/usr/bin/omawarden"
    install -Dm644 "${srcdir}"/omawarden-*/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}"/omawarden-*/org.omarchy.plugin.icyleaf.omarchy-bitwarden.policy "${pkgdir}/usr/share/polkit-1/actions/org.omarchy.plugin.icyleaf.omarchy-bitwarden.policy"
}
