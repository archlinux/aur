# Maintainer: Evandro Begati <evandroalb at gmail dot com>
pkgname=ultrarig-editor-bin
pkgver=14.0.0
_tag=alpha14
pkgrel=1
pkgdesc="Editor for UltraRig pedals (presets/settings over USB or Bluetooth)"
arch=('x86_64')
url="https://ultrarig.app"
license=('LicenseRef-PolyForm-Strict-1.0.0')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core' 'util-linux-libs' 'libsecret' 'alsa-lib')
provides=('ultrarig-editor')
conflicts=('ultrarig-editor')
options=('!strip' '!debug')
source=("https://github.com/manuaguirre9/ultrarig/releases/download/${_tag}/ultrarig-editor_${pkgver}_amd64.deb")
sha256sums=('4ba94eabd0871840884afbd9ab1e1a845dabf140527230fe09b32dfc7d2dec37')

package() {
  bsdtar -xf data.tar.xz -C "$pkgdir"
  # Arch usa /usr/lib (/lib é symlink)
  mkdir -p "$pkgdir/usr/lib"
  mv "$pkgdir/lib/udev" "$pkgdir/usr/lib/"
  rmdir "$pkgdir/lib"
  chmod 4755 "$pkgdir/opt/ultrarig-editor/chrome-sandbox"
  install -Dm644 "$pkgdir/opt/ultrarig-editor/resources/LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
