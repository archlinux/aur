# Maintainer: Evandro Begati <evandroalb at gmail dot com>
pkgname=ultrarig-editor-bin
pkgver=14.1.0
_tag=alpha14.1
pkgrel=1
pkgdesc="Unofficial package of UltraRig Editor, editor for UltraRig pedals. Support: https://github.com/manuaguirre9/ultrarig"
arch=('x86_64')
url="https://ultrarig.app"
license=('LicenseRef-PolyForm-Strict-1.0.0')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core' 'util-linux-libs' 'libsecret' 'alsa-lib')
provides=('ultrarig-editor')
conflicts=('ultrarig-editor')
options=('!strip' '!debug')
_appimage="UltraRig-Editor-${pkgver}-x86_64.AppImage"
source=("https://github.com/manuaguirre9/ultrarig/releases/download/${_tag}/${_appimage}"
        '70-ultrarig.rules')
noextract=("$_appimage")
sha256sums=('4aa85ef3ec9a0af766c9905bdd046a6a82273e4a100b69da7ae6be62f8ce9bb0'
            '737ced0926308261ae06040a192ca678996d1b30defcc3d93e6335ccc9c44c56')

prepare() {
  chmod +x "$_appimage"
  rm -rf squashfs-root
  ./"$_appimage" --appimage-extract >/dev/null
}

package() {
  cd squashfs-root
  install -d "$pkgdir/opt/ultrarig-editor" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership . "$pkgdir/opt/ultrarig-editor/"
  rm -rf "$pkgdir/opt/ultrarig-editor/"{AppRun,.DirIcon,ultrarig-editor.png,ultrarig-editor.desktop,usr}
  chmod -R u=rwX,go=rX "$pkgdir/opt/ultrarig-editor"
  chmod 4755 "$pkgdir/opt/ultrarig-editor/chrome-sandbox"
  ln -s /opt/ultrarig-editor/ultrarig-editor "$pkgdir/usr/bin/ultrarig-editor"

  sed -e 's|^Exec=.*|Exec=/opt/ultrarig-editor/ultrarig-editor %U|' -e '/^X-AppImage/d' ultrarig-editor.desktop |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/ultrarig-editor.desktop"
  install -Dm644 usr/share/icons/hicolor/512x512/apps/ultrarig-editor.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/ultrarig-editor.png"
  install -Dm644 "$srcdir/70-ultrarig.rules" "$pkgdir/usr/lib/udev/rules.d/70-ultrarig.rules"
  install -Dm644 resources/LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
