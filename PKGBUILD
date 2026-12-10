# Maintainer: a2sc <a_dev at a2sc eu>
# Contributer: Georg Nagel <g.schlmm at gmail dot com>

pkgname=livekit-bin
provides=('livekit')
conflicts=('livekit')
pkgver=1.14.0
pkgrel=1
pkgdesc='LiveKit: Real-time video, audio and data for developers'
arch=(x86_64 aarch64 armv7h)
url='https://github.com/livekit/livekit'
license=(Apache)
optdepends=(redis)
options=(!debug)
backup=("etc/livekit/config.yaml")
source=(
  "${url}/archive/refs/tags/v${pkgver}.tar.gz"
  "${pkgname/-bin}.service"
)
source_x86_64=(
    "${url}/releases/download/v${pkgver}/livekit_${pkgver}_linux_amd64.tar.gz"
)

source_aarch64=(
    "${url}/releases/download/v${pkgver}/livekit_${pkgver}_linux_arm64.tar.gz"
)

source_armv7h=(
    "https://github.com/livekit/livekit/releases/download/v${pkgver}/livekit_${pkgver}_linux_armv7.tar.gz"
)

sha256sums=('be703c4c2c70b644039ffe4eec44e88fdb72eb6556c8dc5dc48120987873532d'
            'c23c7576f6ab9e94cde3501581a5732e3678bd51321903cff3171906456c40bf')
sha256sums_x86_64=('9e1e8fccab70d0b5c0c9a507e94d0935fa8aead7aeef9bb4140a1127a1af793b')
sha256sums_aarch64=('30938fd4ffbee4d9e828e5c411342d7d3c9babe4dc0313b6046400ef7c4908c5')
sha256sums_armv7h=('3343dcf9120df51aa82f78023d01e6e31969c2cc328440cf155f3d11a6339065')

package() {
  install -vDm755 "${srcdir}/livekit-server" -t "$pkgdir/usr/bin"
  install -vDm644 ${pkgname/-bin}.service -t "$pkgdir/usr/lib/systemd/system/"
  install -vDm644 ${pkgname/-bin}-$pkgver/config-sample.yaml -T "$pkgdir/etc/$pkgname/config.yaml"
}
