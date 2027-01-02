# Maintainer: itzlassejlv <hello@lassejlv.dk>
pkgname=arego
_version='1.2.6'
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
            'org.freedesktop.secrets: keep your session in a keyring and remember your Figma token (gnome-keyring, kwallet, keepassxc)')
options=('!strip' '!debug')
source_x86_64=("Arego-$_version-linux-x86_64.tar.xz::${_releases}/v$_version/Arego-$_version-linux-x86_64.tar.xz")
sha256sums_x86_64=('c7ebd44f87dd7f218066d94e739272b80a9faaffb63be097476283217fab6d04')
source_aarch64=("Arego-$_version-linux-arm64.tar.xz::${_releases}/v$_version/Arego-$_version-linux-arm64.tar.xz")
sha256sums_aarch64=('9731ad709137f6f2e87687cce40bf04ab657fc36ac5b737bd932eaa61c895bdc')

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
