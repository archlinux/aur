# Maintainer: itzlassejlv <hello@lassejlv.dk>
pkgname=arego
_version='1.1.2'
_releases='https://releases.arego.design'
pkgver=${_version//-/_}
pkgrel=1
pkgdesc="Design with HTML and CSS on a native canvas"
arch=('x86_64' 'aarch64')
url="https://arego.design"
license=('Apache-2.0')
depends=('glibc' 'glib2' 'gcc-libs' 'fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb' 'libx11' 'libxcursor' 'libxi' 'wayland' 'vulkan-icd-loader' 'hicolor-icon-theme' 'shared-mime-info' 'desktop-file-utils')
optdepends=('vulkan-driver: GPU rendering (mesa provides one)'
            'xdg-desktop-portal-impl: open and save dialogs (from your desktop, or xdg-desktop-portal-gtk)'
            'org.freedesktop.secrets: stay signed in and remember your Figma token (gnome-keyring, kwallet, keepassxc)')
options=('!strip' '!debug')
source_x86_64=("Arego-$_version-linux-x86_64.tar.gz::${_releases}/v$_version/Arego-$_version-linux-x86_64.tar.gz")
sha256sums_x86_64=('f069cbeaf0f8985200961751ab235a8b3cf61a940121074e82ee6ed5ce1deeb5')
source_aarch64=("Arego-$_version-linux-arm64.tar.gz::${_releases}/v$_version/Arego-$_version-linux-arm64.tar.gz")
sha256sums_aarch64=('affeeee7949f31e3de29b50d764bf0c3ed650eb0c0868103f0349d78ee5d9940')

package() {
    case "$CARCH" in
        aarch64) cd "Arego-$_version-linux-arm64" ;;
        *) cd "Arego-$_version-linux-$CARCH" ;;
    esac
    install -Dm755 bin/arego "$pkgdir/usr/bin/arego"
    cp -r share "$pkgdir/usr/"
    find "$pkgdir/usr/share" -type d -exec chmod 755 {} +
    find "$pkgdir/usr/share" -type f -exec chmod 644 {} +
}
