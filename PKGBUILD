# Maintainer: Alexis Rossfelder <alexis.aur@liteapp.fr>
pkgname=hermes-webui-desktop-appimage
pkgver=0.7.0
pkgrel=3
pkgdesc="Desktop shell for the Hermes Agent web interface (AppImage)"
arch=('x86_64')
url="https://github.com/hermes-webui/hermes-desktop-rust"
license=('MIT')
depends=('e2fsprogs' 'expat' 'fontconfig' 'freetype2' 'fribidi' 'fuse2' 'libgcc' 'libstdc++' 'gmp'
         'harfbuzz' 'libdrm' 'libglvnd' 'libgpg-error' 'libx11' 'libxcb' 'mesa' 'zlib')
provides=('hermes-webui-desktop')
conflicts=('hermes-webui-desktop')
options=('!strip' '!debug')
_appimage="hermes-webui-desktop-${pkgver}.AppImage"
_gh="https://github.com/hermes-webui/hermes-desktop-rust"
_dl="Hermes.WebUI.Desktop_${pkgver}_lin_x86_64.AppImage"
source=("${_appimage}::$_gh/releases/download/v$pkgver/$_dl"
        "$pkgname-LICENSE-$pkgver::$_gh/raw/v$pkgver/LICENSE")
sha256sums=('b1b0c3b3cd56f8861ce701bb6f5f792ee271ed32648ff9b54545cc862c110c41'
            'b01da3186f839cface22b6ad96d63c93a20d04d7f38188cf0fd027ca806f2477')
noextract=("${_appimage}")

prepare() {
	chmod +x "$srcdir/${_appimage}"
	"$srcdir/${_appimage}" --appimage-extract 'usr/share/icons/*' >/dev/null
}

package() {
	install -Dm755 "$srcdir/${_appimage}" "$pkgdir/opt/hermes-webui-desktop/hermes-webui-desktop.AppImage"

	install -d "$pkgdir/usr/bin"
	ln -s /opt/hermes-webui-desktop/hermes-webui-desktop.AppImage "$pkgdir/usr/bin/hermes-webui-desktop"

	install -d "$pkgdir/usr/share"
	cp -r "$srcdir/squashfs-root/usr/share/icons" "$pkgdir/usr/share/icons"
	find "$pkgdir/usr/share/icons" -type d -empty -delete
	find "$pkgdir/usr/share/icons" -type d -exec chmod 755 {} \;
	find "$pkgdir/usr/share/icons" -type f -exec chmod 644 {} \;

	install -Dm644 "$srcdir/$pkgname-LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

	install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/hermes-webui-desktop.desktop" <<DESKTOP
[Desktop Entry]
Categories=Office;
Comment=Hermes WebUI Desktop — cross-platform shell for hermes-webui
Exec=hermes-webui-desktop
StartupWMClass=hermes-webui-desktop
Icon=hermes-webui-desktop
Name=Hermes WebUI Desktop
Terminal=false
Type=Application
DESKTOP
}
