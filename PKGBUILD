# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Contributor: Csubee <csubee@csubee.hu>
# Contributor: Neptune <neptune650@proton.me>
# Contributor: Polarian <polarian@polarian.dev>
# Contributor: Saghm Rossi <aur@saghm.com>

pkgname=curseforge
pkgver=1.342.0_45837
pkgrel=2
pkgdesc="CurseForge desktop client for Linux"
arch=('x86_64')
depends=(
  alsa-lib     # libasound.so.2
  at-spi2-core # libatk-1.0.so.0, libatk-bridge-2.0.so.0, libatspi.so.0
  cairo        # libcairo.so.2
  dbus         # libdbus-1.so.3
  expat        # libexpat.so.1
  glib2        # libgio-2.0.so.0, libglib-2.0.so.0, libgobject-2.0.so.0
  glibc        # ld-linux-x86-64.so.2, libc.so.6, libdl.so.2, libm.so.6, libpthread.so.0, librt.so.1
  gtk3         # libgtk-3.so.0
  hicolor-icon-theme
  libcups       # libcups.so.2
  libgcc        # libgcc_s.so.1
  libstdc++     # libstdc++.so.6
  libx11        # libX11.so.6
  libxcb        # libxcb.so.1
  libxcomposite # libXcomposite.so.1
  libxdamage    # libXdamage.so.1
  libxext       # libXext.so.6
  libxfixes     # libXfixes.so.3
  libxkbcommon  # libxkbcommon.so.0
  libxrandr     # libXrandr.so.2
  mesa          # libgbm.so.1
  nspr          # libnspr4.so
  nss           # libnss3.so, libnssutil3.so, libsmime3.so
  pango         # libpango-1.0.so.0
  systemd-libs  # libudev.so.1
)
url="https://curseforge.com"
license=('LicenseRef-overwolf' 'MIT' 'LicenseRef-chromium-licenses')
options=(!strip !debug)
source=(
  "CurseForge_${pkgver/_/-}_amd64.deb::https://curseforge.overwolf.com/electron/linux/CurseForge_${pkgver/_/-}_amd64.deb"
  'overwolf.license'
)
sha256sums=('cb0008d24e05580dc86c5a4f2b2d8d2edef53e07d1d87075750bda372e89396d'
            '135c7ffeb81f4a7ee95a5879651b679e0d1ef9d13c7aa7c262386ad97b48d62f')

package() {
  bsdtar -xf data.tar.xz -C "${pkgdir}/"

  mv "${pkgdir}/opt/CurseForge" "${pkgdir}/opt/${pkgname}"

  sed -i "s:/opt/CurseForge:/opt/${pkgname}:" "${pkgdir}/usr/share/applications/${pkgname}.desktop"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${pkgname}/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

  install -Dm644 "overwolf.license" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgdir}/opt/${pkgname}/LICENSE.electron.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${pkgdir}/opt/${pkgname}/LICENSES.chromium.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
