# Maintainer: Evandro Begati <evandroalb at gmail dot com>
pkgname=ultrarig-cube-editor-bin
_tag=cube-u39
_appver=14.1.0-cube.a4875c25
pkgver=14.1.0.u39
pkgrel=1
pkgdesc="Unofficial package of UltraRig Cube Editor, editor for the Cube Baby running UltraRig. Support: https://github.com/manuaguirre9/ultrarig"
arch=('x86_64')
url="https://ultrarig.app/cube"
license=('LicenseRef-PolyForm-Strict-1.0.0')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core' 'util-linux-libs' 'libsecret' 'alsa-lib')
provides=('ultrarig-cube-editor')
conflicts=('ultrarig-cube-editor')
options=('!strip' '!debug')
_appimage="UltraRig-Cube-Editor-${_appver}-x86_64.AppImage"
source=("https://github.com/manuaguirre9/ultrarig/releases/download/${_tag}/${_appimage}")
noextract=("$_appimage")
sha256sums=('56183f898f357b4ac6832a5de995613881269f0f63c44867be7662a709780570')

prepare() {
  chmod +x "$_appimage"
  rm -rf squashfs-root
  ./"$_appimage" --appimage-extract >/dev/null
}

package() {
  cd squashfs-root
  install -d "$pkgdir/opt/ultrarig-cube-editor" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership . "$pkgdir/opt/ultrarig-cube-editor/"
  rm -rf "$pkgdir/opt/ultrarig-cube-editor/"{AppRun,.DirIcon,ultrarig-cube-editor.png,ultrarig-cube-editor.desktop,usr}
  chmod -R u=rwX,go=rX "$pkgdir/opt/ultrarig-cube-editor"
  chmod 4755 "$pkgdir/opt/ultrarig-cube-editor/chrome-sandbox"
  ln -s /opt/ultrarig-cube-editor/ultrarig-cube-editor "$pkgdir/usr/bin/ultrarig-cube-editor"

  sed -e 's|^Exec=.*|Exec=/opt/ultrarig-cube-editor/ultrarig-cube-editor %U|' -e '/^X-AppImage/d' ultrarig-cube-editor.desktop |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/ultrarig-cube-editor.desktop"
  install -Dm644 usr/share/icons/hicolor/512x512/apps/ultrarig-cube-editor.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/ultrarig-cube-editor.png"
  install -Dm644 resources/LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
