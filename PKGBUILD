# Maintainer: huochenghai <huochenghai@gmail.com>
pkgname="alma-desktop-bin"
pkgver=0.4.2798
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
sha256sums_x86_64=('a2e7cd11de8c6d4afb567bf8db19a5c24bc8e35dccfbefa54c43d9c785c6483a')
sha256sums_aarch64=('fc6fcdfa357c7eb0967ae5abf3923316a826c7a17a15bcc0abd721fa79ae3ab7')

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
