# Maintainer: a2sc <a_dev at a2sc eu>
# Contributer: Georg Nagel <g.schlmm at gmail dot com>

pkgname=livekit-bin
provides=('livekit')
conflicts=('livekit')
pkgver=1.14.1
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

sha256sums=('89382b8770c6da8e1ee1f5b61144582b152fe42ecc12ccb35b7bba9508767f73'
            'c23c7576f6ab9e94cde3501581a5732e3678bd51321903cff3171906456c40bf')
sha256sums_x86_64=('29343c0fec9fd0ef87e68fd339eb7aae4b8c9c22217db7b5695bb0290f91eb54')
sha256sums_aarch64=('b1c0e69aee187f43b31bf819abd269458a1d592cea10a6b2e7b839739740d21b')
sha256sums_armv7h=('26f1e994dea165bf3bc15326df1be86dc510747ae7f58b714ab846496b5cbfde')

package() {
  install -vDm755 "${srcdir}/livekit-server" -t "$pkgdir/usr/bin"
  install -vDm644 ${pkgname/-bin}.service -t "$pkgdir/usr/lib/systemd/system/"
  install -vDm644 ${pkgname/-bin}-$pkgver/config-sample.yaml -T "$pkgdir/etc/$pkgname/config.yaml"
}
