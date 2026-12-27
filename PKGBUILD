# Maintainer: Evandro Begati <evandroalb at gmail dot com>
pkgname=ultrarig-installer-cube-bin
pkgver=39
_build=14fab
pkgrel=1
pkgdesc="Unofficial package of the UltraRig firmware installer for the Cube Baby (beta). Support: https://github.com/manuaguirre9/ultrarig"
arch=('x86_64')
url="https://ultrarig.app/cube"
license=('LicenseRef-PolyForm-Strict-1.0.0')
depends=('polkit' 'glibc' 'libxcb' 'fontconfig' 'freetype2' 'systemd-libs' 'zlib')
options=('!strip' '!debug')
_tag="cube-u${pkgver}"
_name="UltraRig-Cube-Installer-U${pkgver}-${_build}-linux-x64"
source=("https://github.com/manuaguirre9/ultrarig/releases/download/${_tag}/${_name}.tar.gz"
        "LICENSE-${pkgver}.md::https://raw.githubusercontent.com/manuaguirre9/ultrarig/${_tag}/LICENSE.md")
sha256sums=('3a3e00508f81d1e5a12ff4d8d5b24c3d36da4d5d3ca0d6b0e16f67c0c1a6aa9d'
            '9e3e496485a5187844245b76ad148e7287e3cc70a109c6662179e793173cc88c')

package() {
  local _dir=/opt/ultrarig-installer-cube
  install -d "$pkgdir$_dir" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership "$srcdir/$_name/." "$pkgdir$_dir/"
  chmod -R u=rwX,go=rX "$pkgdir$_dir"
  ln -s "$_dir/ultrarig-cube-installer" "$pkgdir/usr/bin/ultrarig-installer-cube"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/ultrarig-installer-cube.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=UltraRig Installer (Cube Baby)
Comment=Install or update UltraRig on a Cube Baby pedal (unofficial package, beta)
Exec=/usr/bin/ultrarig-installer-cube
Icon=system-software-install
Terminal=false
Categories=AudioVideo;Utility;
DESKTOP
  install -Dm644 "$srcdir/LICENSE-${pkgver}.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
  install -Dm644 "$srcdir/$_name/THIRD_PARTY_LICENSES.txt" "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.txt"
}
