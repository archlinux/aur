# Maintainer: Evandro Begati <evandroalb at gmail dot com>
pkgname=ultrarig-installer-blackbox-bin
pkgver=14.1
pkgrel=1
pkgdesc="Unofficial package of the UltraRig firmware installer for the Black Box (beta). Support: https://github.com/manuaguirre9/ultrarig"
arch=('x86_64')
url="https://ultrarig.app"
license=('LicenseRef-PolyForm-Strict-1.0.0')
depends=('polkit' 'fontconfig' 'freetype2' 'libxft' 'libxss' 'libxext' 'libxrender' 'systemd-libs' 'zlib')
options=('!strip' '!debug')
_tag="alpha${pkgver}-blackbox"
_file="UltraRig-alpha${pkgver}-blackbox-linux-x64.tar.gz"
source=("https://github.com/manuaguirre9/ultrarig/releases/download/${_tag}/${_file}")
sha256sums=('df6f77a1acf84c53be64c060deb1a27ae015988d2197c723c34a6f4c020060cb')

package() {
  local _dir=/opt/ultrarig-installer-blackbox
  install -d "$pkgdir$_dir" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership "$srcdir/UltraRig-Installer/." "$pkgdir$_dir/"
  chmod -R u=rwX,go=rX "$pkgdir$_dir"
  ln -s "$_dir/ultrarig-installer" "$pkgdir/usr/bin/ultrarig-installer-blackbox"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/ultrarig-installer-blackbox.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=UltraRig Installer (Black Box)
Comment=Install or update UltraRig on a Black Box pedal (unofficial package, beta)
Exec=/usr/bin/ultrarig-installer-blackbox
Icon=system-software-install
Terminal=false
Categories=AudioVideo;Utility;
DESKTOP
  install -Dm644 "$srcdir/UltraRig-Installer/LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
