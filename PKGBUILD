# Maintainer: ariurn <admin@ariurn.com>

pkgname=happ-desktop-bin
pkgver=4.9.6
pkgrel=1
pkgdesc="Happ — user-friendly GUI client for xray-core with TUN/VPN and anti-censorship"
url="https://happ.su"
license=('custom:Proprietary')
provides=('happ' 'happ-desktop')
conflicts=('happ' 'happ-desktop')
install="${pkgname}.install"
options=('!strip')
noextract=("${pkgname}-${pkgver}-x86_64.pkg.tar.zst" "${pkgname}-${pkgver}-aarch64.pkg.tar.zst")

package() {
    tar -xf "${srcdir}/${pkgname}-${pkgver}-${CARCH}.pkg.tar.zst" -C "${pkgdir}" \
        --exclude='.PKGINFO' --exclude='.MTREE' --exclude='.INSTALL'
}












arch=('x86_64' 'aarch64')
_release_tag='4.9.6'
source_x86_64=("${pkgname}-${pkgver}-x86_64.pkg.tar.zst::https://github.com/Happ-proxy/happ-desktop/releases/download/${_release_tag}/Happ.linux.x64.pkg.tar.zst")
sha256sums_x86_64=('903c17c4deb8d77b5a4e35c2708e4321d6290e0c33a89bb6eb0bf05c763e5e35')
depends_x86_64=('glibc' 'libx11' 'libxcursor' 'libxkbcommon-x11' 'wayland' 'libsm' 'libice' 'libglvnd' 'dbus' 'fontconfig' 'freetype2' 'libxcb' 'xcb-util-cursor' 'xcb-util-image' 'xcb-util-keysyms' 'xcb-util-renderutil' 'xcb-util-wm' 'hicolor-icon-theme')
optdepends_x86_64=('polkit: privilege elevation for daemon operations')
source_aarch64=("${pkgname}-${pkgver}-aarch64.pkg.tar.zst::https://github.com/Happ-proxy/happ-desktop/releases/download/${_release_tag}/Happ.linux.arm64.pkg.tar.zst")
sha256sums_aarch64=('a38a1a5297231ac33db8fe3ba1e4ce2ef56415ca91e0038f47d36a94eb20652d')
depends_aarch64=('glibc' 'libx11' 'libxcursor' 'libxkbcommon-x11' 'wayland' 'libsm' 'libice' 'libglvnd' 'dbus' 'fontconfig' 'freetype2' 'libxcb' 'xcb-util-cursor' 'xcb-util-image' 'xcb-util-keysyms' 'xcb-util-renderutil' 'xcb-util-wm' 'hicolor-icon-theme')
optdepends_aarch64=('polkit: privilege elevation for daemon operations')
