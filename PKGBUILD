# Maintainer: Neal Peng <vimlinux@proton.me>
# Prebuilt binaries from upstream GitHub Release. Named wake-agent-bin
# because AUR's "wake" is the unrelated SiFive build tool.
pkgname=wake-agent-bin
pkgver=0.11.1
pkgrel=1
pkgdesc='Browse, search and resume your coding agent sessions'
arch=('x86_64')
url='https://github.com/iAmCorey/Wake'
license=('MIT')
depends=('glibc' 'gcc-libs' 'libxcb' 'libxkbcommon')
# File conflicts with the SiFive "wake" package (/usr/bin/wake)
conflicts=('wake')
source=("wake-agent-bin-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/wake-${pkgver}-linux-amd64.tar.gz"
    "wake-agent-bin-LICENSE::https://raw.githubusercontent.com/iAmCorey/Wake/v${pkgver}/LICENSE")
sha256sums=('b2121a96c8fe165351ca5a6dfe3f0f421163df3231e1141b15277d70da57244e'
            'f55cdc249d70963038f7c17973d0a16c58a490912da7404274f0dfaddbdc7cf2')

package() {
    cd "${srcdir}/wake-${pkgver}-linux-amd64"

    # Binaries
    install -Dm755 wake -t "${pkgdir}/usr/bin/"
    install -Dm755 wake-cli -t "${pkgdir}/usr/bin/"
    install -Dm755 wake-mcp -t "${pkgdir}/usr/bin/"

    # Desktop entry and icon (wake:// scheme is registered via MimeType)
    install -Dm644 wake.desktop -t "${pkgdir}/usr/share/applications/"
    install -Dm644 wake.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/wake.svg"

    # License
    install -Dm644 "${srcdir}/wake-agent-bin-LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
