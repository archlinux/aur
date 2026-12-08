# Maintainer: Mahmoud Al Nagar <your-email@example.com>
pkgname=rusty-teams-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="Lightweight native Microsoft Teams client written in Rust with GPUI (pre-built binary)"
arch=('x86_64')
url="https://github.com/danieldaeschle/rusty-teams"
license=('MIT' 'Apache-2.0')
depends=('wayland' 'libxkbcommon' 'vulkan-icd-loader' 'openssl' 'dbus' 'fontconfig' 'freetype2')
provides=('rusty-teams')
conflicts=('rusty-teams' 'rusty-teams-git')
options=('!strip')
source=("${pkgname}-${pkgver}.pkg.tar.zst::${url}/releases/download/v${pkgver}/rusty-teams-${pkgver}-linux-x86_64.pkg.tar.zst")
sha256sums=('8e2efccd8fbf5d737b0cc6ea94222cd2b2ba179070ccd42332de8dd21d494a3e')

package() {
    if [[ -d "${srcdir}/usr" ]]; then
        cp -r --no-preserve=ownership "${srcdir}/usr" "${pkgdir}/"
    fi
    if [[ -d "${srcdir}/opt" ]]; then
        cp -r --no-preserve=ownership "${srcdir}/opt" "${pkgdir}/"
    fi
}
