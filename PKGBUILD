# Maintainer: Evandro Begati <evandroalb at gmail dot com>
pkgbase=ultrarig-installer-bin
pkgname=('ultrarig-installer-tank-v1-bin'
         'ultrarig-installer-tank-v2-bin'
         'ultrarig-installer-blackbox-bin'
         'ultrarig-installer-mini-bin')
pkgver=14.1
pkgrel=1
pkgdesc="Unofficial package of the UltraRig firmware installer (beta). Support: https://github.com/manuaguirre9/ultrarig"
arch=('x86_64')
url="https://ultrarig.app"
license=('LicenseRef-PolyForm-Strict-1.0.0')
depends=('polkit' 'fontconfig' 'freetype2' 'libxft' 'libxss' 'libxext' 'libxrender' 'systemd-libs' 'zlib')
options=('!strip' '!debug')
_gh="https://github.com/manuaguirre9/ultrarig/releases/download"
# model:release tag suffix:file suffix
_models=('tank-v1::v1' 'tank-v2::v2' 'blackbox:-blackbox:blackbox' 'mini:-mini:mini')
source=()
noextract=()
for _m in "${_models[@]}"; do
  IFS=: read -r _n _t _f <<<"$_m"
  source+=("UltraRig-alpha${pkgver}-${_f}-linux-x64.tar.gz::${_gh}/alpha${pkgver}${_t}/UltraRig-alpha${pkgver}-${_f}-linux-x64.tar.gz")
  noextract+=("UltraRig-alpha${pkgver}-${_f}-linux-x64.tar.gz")
done
sha256sums=('e8574885fae2c06089a94f77020e30ebf06c63b4df6f22e1c7c3fc7b8529abd0'
            '0443fa2cb591df2ed7c834d14eff08586ba71d0ea8ede7587a95a0b0e5ef28e0'
            'df6f77a1acf84c53be64c060deb1a27ae015988d2197c723c34a6f4c020060cb'
            'ebb82c224983aa25e5969f7fe13b3850ace9a42fe51e8ce20f25057bea7ac6b2')

prepare() {
  for _m in "${_models[@]}"; do
    IFS=: read -r _n _t _f <<<"$_m"
    rm -rf "$_n" && mkdir "$_n"
    bsdtar -xf "UltraRig-alpha${pkgver}-${_f}-linux-x64.tar.gz" -C "$_n" --strip-components 1
  done
}

_package() {
  local _n=$1 _label=$2 _dir=/opt/ultrarig-installer-$1
  install -d "$pkgdir$_dir" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership "$srcdir/$_n/." "$pkgdir$_dir/"
  chmod -R u=rwX,go=rX "$pkgdir$_dir"
  ln -s "$_dir/ultrarig-installer" "$pkgdir/usr/bin/ultrarig-installer-$_n"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/ultrarig-installer-$_n.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=UltraRig Installer ($_label)
Comment=Install or update UltraRig on a $_label pedal (unofficial package, beta)
Exec=/usr/bin/ultrarig-installer-$_n
Icon=system-software-install
Terminal=false
Categories=AudioVideo;Utility;
DESKTOP
  install -Dm644 "$srcdir/$_n/LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}

package_ultrarig-installer-tank-v1-bin() {
  pkgdesc="Unofficial package of the UltraRig firmware installer for Tank-G and Tank-B v1 (beta). Support: https://github.com/manuaguirre9/ultrarig"
  _package tank-v1 "Tank-G/Tank-B v1"
}
package_ultrarig-installer-tank-v2-bin() {
  pkgdesc="Unofficial package of the UltraRig firmware installer for Tank-G and Tank-B v2 (beta). Support: https://github.com/manuaguirre9/ultrarig"
  _package tank-v2 "Tank-G/Tank-B v2"
}
package_ultrarig-installer-blackbox-bin() {
  pkgdesc="Unofficial package of the UltraRig firmware installer for the Black Box (beta). Support: https://github.com/manuaguirre9/ultrarig"
  _package blackbox "Black Box"
}
package_ultrarig-installer-mini-bin() {
  pkgdesc="Unofficial package of the UltraRig firmware installer for the Tank Mini (beta). Support: https://github.com/manuaguirre9/ultrarig"
  _package mini "Tank Mini"
}
