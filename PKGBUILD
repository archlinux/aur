# Maintainer: Evandro Begati <evandroalb at gmail dot com>
pkgname=ultrarig-installer-mini-bin
pkgver=14.1
pkgrel=1
pkgdesc="Unofficial package of the UltraRig firmware installer for the Tank Mini (beta). Support: https://github.com/manuaguirre9/ultrarig"
arch=('x86_64')
url="https://ultrarig.app"
license=('LicenseRef-PolyForm-Strict-1.0.0')
depends=('polkit' 'fontconfig' 'freetype2' 'libxft' 'libxss' 'libxext' 'libxrender' 'systemd-libs' 'zlib')
options=('!strip' '!debug')
_tag="alpha${pkgver}-mini"
_file="UltraRig-alpha${pkgver}-mini-linux-x64.tar.gz"
source=("https://github.com/manuaguirre9/ultrarig/releases/download/${_tag}/${_file}")
sha256sums=('ebb82c224983aa25e5969f7fe13b3850ace9a42fe51e8ce20f25057bea7ac6b2')

package() {
  local _dir=/opt/ultrarig-installer-mini
  install -d "$pkgdir$_dir" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership "$srcdir/UltraRig-Installer/." "$pkgdir$_dir/"
  chmod -R u=rwX,go=rX "$pkgdir$_dir"
  ln -s "$_dir/ultrarig-installer" "$pkgdir/usr/bin/ultrarig-installer-mini"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/ultrarig-installer-mini.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=UltraRig Installer (Tank Mini)
Comment=Install or update UltraRig on a Tank Mini pedal (unofficial package, beta)
Exec=/usr/bin/ultrarig-installer-mini
Icon=system-software-install
Terminal=false
Categories=AudioVideo;Utility;
DESKTOP
  install -Dm644 "$srcdir/UltraRig-Installer/LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
