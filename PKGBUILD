# Maintainer: huochenghai <huochenghai@gmail.com>
pkgname="alma-desktop-bin"
pkgver=0.4.2924
pkgrel=1
pkgdesc="A beautiful desktop application that unifies your AI experience. Seamlessly switch between OpenAI, Anthropic, Google Gemini, and custom providers."
arch=("x86_64" "aarch64")
url="https://alma.now"
_github_url="https://github.com/yetone/alma-releases"
makedepends=("libarchive")
depends=(libxcomposite nss libxdamage nodejs libxfixes libxext gcc-libs pango expat cairo vulkan-icd-loader nspr libxcb dbus glibc gtk3 libx11 bash at-spi2-core mesa alsa-lib glib2 libxrandr hicolor-icon-theme python libcups libxkbcommon systemd-libs java-runtime)
provides=("alma=${pkgver}")
conflicts=(alma-appimage)
license=("LicenseRef-custom")
source_x86_64=("${_github_url}/releases/download/v${pkgver}/alma-${pkgver}-linux-amd64.deb")
source_aarch64=("${_github_url}/releases/download/v${pkgver}/alma-${pkgver}-linux-arm64.deb")
sha256sums_x86_64=('4676d01a5ebb3de8b04e931d9c05eee7ac6ce0eb4944df2a8fa0c3e2b2e22d49')
sha256sums_aarch64=('7210c18ea7cbcc6ccaf949d52ec1fb05914b2d6b7152020b2515d8a2da53b6e3')

prepare() {
        local deb_arch deb member
        case "${CARCH}" in
                x86_64) deb_arch='amd64' ;;
                aarch64) deb_arch='arm64' ;;
        esac
        deb="alma-${pkgver}-linux-${deb_arch}.deb"
        member=$(bsdtar -tf "$deb" | grep -E '^data\.tar\.[^/]+/?$' | head -1)
        member=${member%/}
        bsdtar -xOf "$deb" "$member" | bsdtar -xf -
}

package() {
        cd $srcdir
        cp -R usr ${pkgdir}
        cp -R opt ${pkgdir}
}
