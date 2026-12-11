# Maintainer: Misaka 19465 <19465@misakanet.team>
# Thanks to the original maintainer zlicdt <xkicdt1@gmail.com>.

pkgname=open-orpheus-bin
pkgver=0.22.1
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
    '5b6a7b52a78138d3623786ac0322fe7da5ac376ab268dd82532a58a502922564'
)
source_aarch64=(
    "${_upstream_pkgname}_${pkgver}-1_arm64.deb::https://github.com/YUCLing/open-orpheus/releases/download/v${pkgver}/${_upstream_pkgname}_${pkgver}-1_arm64.deb"
)
sha256sums_aarch64=(
    'f94e5c3c7492ece54ab471a6bf38ff66762d84d203f5c52b12e107ce922af5f6'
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
