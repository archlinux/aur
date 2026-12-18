# Maintainer: AraneusRota

pkgname=tammy-bin
pkgver=26.12.2
pkgrel=1
pkgdesc='A fast and secure Matrix messenger using Kotlin Multiplatform and Trixnity.'
arch=('x86_64')
url='https://tammy.connect2x.de'
license=('AGPL-3.0-or-later')
depends=(
  'alsa-lib'
  'fontconfig'
  'freetype2'
  'glibc'
  'libglvnd'
  'libstdc++'
  'libx11'
  'libxext'
  'libxi'
  'libxkbcommon'
  'libxrender'
  'libxtst'
  'ttf-font'
  'wayland'
  'xdg-utils'
  'zlib'
)
provides=("tammy=${pkgver}")
conflicts=('tammy')
options=('!strip' '!debug')
source=("https://gitlab.com/api/v4/projects/61851918/packages/generic/Tammy-Linux-x64.zip/${pkgver}/Tammy-Linux-x64-${pkgver}.zip")
sha256sums=('29ad41879685541ec3a21dd1b9b3828fdf7e20e25ce9687fed9db7f6973e0fe1')

package() {
  local appdir="${pkgdir}/opt/tammy"
  local appid='de.connect2x.tammy'

  install -d "$appdir" "${pkgdir}/usr/bin" "${pkgdir}/usr/share/applications"
  cp -a "${srcdir}/Tammy/." "$appdir/"

  # The upstream ZIP omits the executable bits.
  chmod 755 "$appdir/bin/Tammy" \
    "$appdir/lib/runtime/lib/jexec" "$appdir/lib/runtime/lib/jspawnhelper"
  ln -s /opt/tammy/bin/Tammy "${pkgdir}/usr/bin/tammy"

  install -Dm644 "$appdir/lib/Tammy.png" "${pkgdir}/usr/share/pixmaps/${appid}.png"
  cat > "${pkgdir}/usr/share/applications/${appid}.desktop" <<EOF
[Desktop Entry]
Name=Tammy
Comment=Matrix messenger
Exec=tammy %U
Icon=${appid}
Terminal=false
Type=Application
Categories=Network;InstantMessaging;
MimeType=x-scheme-handler/${appid};
EOF
}
