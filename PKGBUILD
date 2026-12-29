# Maintainer: huochenghai <huochenghai@gmail.com>
pkgname="alma-desktop-bin"
pkgver=0.4.3199
pkgrel=1
pkgdesc="A beautiful desktop application that unifies your AI experience. Seamlessly switch between OpenAI, Anthropic, Google Gemini, and custom providers."
arch=("x86_64" "aarch64")
url="https://alma.now"
_github_url="https://github.com/yetone/alma-releases"
makedepends=("libarchive")
depends=(libxcomposite nss libxdamage nodejs libxfixes libxext libgcc libstdc++ libgomp pango expat cairo vulkan-icd-loader nspr libxcb dbus glibc gtk3 libx11 bash at-spi2-core mesa alsa-lib glib2 libxrandr hicolor-icon-theme python libcups libxkbcommon systemd-libs java-runtime)
provides=("alma=${pkgver}")
conflicts=(alma-appimage)
license=("LicenseRef-custom")
source_x86_64=("${_github_url}/releases/download/v${pkgver}/alma-${pkgver}-linux-amd64.deb")
source_aarch64=("${_github_url}/releases/download/v${pkgver}/alma-${pkgver}-linux-arm64.deb")
sha256sums_x86_64=('f21092961820d9dc3bafa9b6bfc74edabe8f92ea290640b8e4b1d69753cf18dc')
sha256sums_aarch64=('7c068a32b90191fec0171791e93aaa2fb8cf82f2d8e8ef9afe66d4b35bb5cc03')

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
