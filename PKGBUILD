# Maintainer: Clover Yan <i at cloveryan dot com>

pkgname=ckman-bin
pkgver=0.2.3
pkgrel=1
pkgdesc="CanoKey management CLI (device config, OATH, PIV, OpenPGP, FIDO2)"
arch=('x86_64' 'aarch64')
url="https://github.com/canokeys/canokey-manager"
license=('Apache-2.0')
depends=('pcsclite' 'systemd-libs' 'ccid')
provides=('ckman')
conflicts=('ckman')
options=('!strip' '!debug')

source=("ckman-${pkgver}-src.tar.gz::${url}/releases/download/v${pkgver}/source.tar.gz")
source_x86_64=("${url}/releases/download/v${pkgver}/ckman-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${url}/releases/download/v${pkgver}/ckman-aarch64-unknown-linux-gnu.tar.xz")
sha256sums=('a8d9e0885715d80f40f177b70defb8fc5a7cedf0b69905f8e982943e887c9069')
sha256sums_x86_64=('949b6f1d22665729261fa3873b98e36fd72bce20c55d87715491a34ce950b7fc')
sha256sums_aarch64=('c3ace451826cb37a9cf430bf95bbd98c3acd74ea037e8d7cd37301079f1c8f43')

package() {
    cd "${srcdir}/ckman-${CARCH}-unknown-linux-gnu"
    install -Dm755 ckman "${pkgdir}/usr/bin/ckman"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    cd "${srcdir}/ckman-${pkgver}"
    install -d "${pkgdir}/usr/share/man/man1"
    install -Dm644 man/*.1 -t "${pkgdir}/usr/share/man/man1"
}
