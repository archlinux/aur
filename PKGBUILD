# Maintainer: Misaka 19465 <19465@misakanet.team>
# Thanks to the original maintainer zlicdt <xkicdt1@gmail.com>.

pkgname=open-orpheus-bin
pkgver=0.21.0
pkgrel=1
_upstream_pkgname=open-orpheus
pkgdesc="An open-source implementation of Netease Cloud Music's Orpheus browser host."
arch=('x86_64' 'aarch64')
url="https://github.com/YUCLing/open-orpheus"
license=('MIT')
depends=(
    'alsa-lib'
    'gtk3'
    'libnotify'
    'nss'
    'xdg-utils'
    'at-spi2-core'
    'libdrm'
    'mesa'
    'libxcb'
)
makedepends=('libarchive')
provides=("${_upstream_pkgname}=${pkgver}")
conflicts=("${_upstream_pkgname}")
source=(
    "LICENSE"
)
sha256sums=(
    '4499595d653b7a9e65001bb09239e6fb5d33e650d1f9db808ce87905021e9ff8'
)
# Upstream publishes Debian packages named with Debian architecture names.
source_x86_64=(
    "${_upstream_pkgname}_${pkgver}-1_amd64.deb::https://github.com/YUCLing/open-orpheus/releases/download/v${pkgver}/${_upstream_pkgname}_${pkgver}-1_amd64.deb"
)
sha256sums_x86_64=(
    '5694904b8f5da94c9b6483b249ded7085b86f94567ad3b01efb06c8f22188d6d'
)
source_aarch64=(
    "${_upstream_pkgname}_${pkgver}-1_arm64.deb::https://github.com/YUCLing/open-orpheus/releases/download/v${pkgver}/${_upstream_pkgname}_${pkgver}-1_arm64.deb"
)
sha256sums_aarch64=(
    'f89135d9150c3de39c0f753ad55d297dec220cf1a995e8780297d7635a9c35c0'
)

case "${CARCH}" in
    x86_64) _debarch=amd64 ;;
    aarch64) _debarch=arm64 ;;
esac

prepare() {
    ar x "${srcdir}/${_upstream_pkgname}_${pkgver}-1_${_debarch}.deb"
}

package() {
    bsdtar -xf "${srcdir}/data.tar.zst" -C "${pkgdir}" --no-same-owner
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
