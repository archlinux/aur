# Maintainer: Evandro Begati <evandroalb at gmail dot com>
pkgname=ultrarig-installer-tank-v1-bin
pkgver=14.1
pkgrel=1
pkgdesc="Unofficial package of the UltraRig firmware installer for Tank-G and Tank-B v1 (beta). Support: https://github.com/manuaguirre9/ultrarig"
arch=('x86_64')
url="https://ultrarig.app"
license=('LicenseRef-PolyForm-Strict-1.0.0')
depends=('polkit' 'fontconfig' 'freetype2' 'libxft' 'libxss' 'libxext' 'libxrender' 'systemd-libs' 'zlib')
options=('!strip' '!debug')
_tag="alpha${pkgver}"
_file="UltraRig-alpha${pkgver}-v1-linux-x64.tar.gz"
source=("https://github.com/manuaguirre9/ultrarig/releases/download/${_tag}/${_file}")
sha256sums=('e8574885fae2c06089a94f77020e30ebf06c63b4df6f22e1c7c3fc7b8529abd0')

package() {
  local _dir=/opt/ultrarig-installer-tank-v1
  install -d "$pkgdir$_dir" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership "$srcdir/UltraRig-Installer/." "$pkgdir$_dir/"
  chmod -R u=rwX,go=rX "$pkgdir$_dir"
  ln -s "$_dir/ultrarig-installer" "$pkgdir/usr/bin/ultrarig-installer-tank-v1"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/ultrarig-installer-tank-v1.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=UltraRig Installer (Tank-G/Tank-B v1)
Comment=Install or update UltraRig on a Tank-G/Tank-B v1 pedal (unofficial package, beta)
Exec=/usr/bin/ultrarig-installer-tank-v1
Icon=system-software-install
Terminal=false
Categories=AudioVideo;Utility;
DESKTOP
  install -Dm644 "$srcdir/UltraRig-Installer/LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
