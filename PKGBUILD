# Maintainer: Bink
pkgname=dmarc-report-viewer-bin
pkgver=2.7.3
pkgrel=1
pkgdesc="Standalone DMARC and SMTP TLS report viewer with embedded HTTP server"
arch=('x86_64')
url="https://github.com/cry-inc/dmarc-report-viewer"
license=('MIT')
install=dmarc-report-viewer-bin.install
source=("${url}/releases/download/${pkgver}/linux-${CARCH}.zip"
        'LICENSE')
sha256sums=('e881c5d8f76240df575249c2da680fbceab19c21229e405b3a00b8ba8097a8d9'
            'd535da0d08dad6a00ce7a905f72aa497682409916005dea60e940ae454138d66')
b2sums=('79ceb6c618d2ddff6d46dc614bc290bb599487943b7796b849a71287ea40cfc0ee648ca069b88577ca9ed198bcf4763b3f7d81aca6eb266d35382e7cbdbbe6c5'
        '6ce77c7aa5aa6136c651ce6256de2c18ef66fa00e55f8347857787e3f3fb8430b18a0ced8f1a78fe141e48f05669fa9ce326e62c8cf241818ac6e7765c73658d')

package() {
    install -Dm755 "${srcdir}/linux-${CARCH}/dmarc-report-viewer" "${pkgdir}/usr/bin/dmarc-report-viewer"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
