# Maintainer: Nikos Toutountzoglou <nikos.toutou@protonmail.com>

pkgname=snmpb-bin
pkgver=2.0.6
pkgrel=1
pkgdesc="Desktop SNMP MIB browser, editor and trap receiver written in Qt 6"
arch=('x86_64')
url="https://github.com/nt74-labs/snmpb"
license=('GPL-2.0-or-later')
depends=(
  'bash'
  'e2fsprogs'
  'fontconfig'
  'freetype2'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libgpg-error'
  'libstdc++'
  'libx11'
  'libxcb'
  'zlib'
)
makedepends=('librsvg' 'patchelf')
optdepends=(
  'org.freedesktop.secrets: store SNMP credentials in the system keyring'
  'polkit: privileged trap ports through pkexec'
  'sudo: privileged trap ports when pkexec is unavailable'
)
provides=('snmpb')
conflicts=('snmpb')
options=('!debug' '!emptydirs')
_appimage="SnmpB-${pkgver}-${CARCH}.AppImage"
_url="https://github.com/nt74-labs/snmpb/releases/download/v${pkgver}"
source=(
  'snmpb.sh'
  "${_appimage}::${_url}/${_appimage}"
)
sha256sums=(
  '7aec75ec7e444c58f5f34cf659fb07d04bda4beec316b2d379cf547fb1f3c8d5'
  '5dd03ddaaf018365bdcbf15ea970e4b9d21aea6ce73f88b2a72284e4e9fde7dc'
)

prepare() {
  chmod +x "${_appimage}"
  ./"${_appimage}" --appimage-extract
}

package() {
  local appdir="${srcdir}/squashfs-root"
  local bundle="${pkgdir}/usr/lib/${pkgname}"
  local size

  install -d "${bundle}/share"
  cp -a "${appdir}/usr/bin" "${appdir}/usr/lib" "${appdir}/usr/plugins" \
    "${appdir}/usr/translations" "${bundle}/"
  cp -a "${appdir}/usr/share/snmpb" "${bundle}/share/"

  patchelf --set-rpath '$ORIGIN/..' \
    "${bundle}/lib/ossl-modules/legacy.so"

  install -Dm755 "${srcdir}/snmpb.sh" "${pkgdir}/usr/bin/snmpb"

  install -Dm644 "${appdir}/usr/share/applications/org.snmpb.SnmpB.desktop" \
    "${pkgdir}/usr/share/applications/org.snmpb.SnmpB.desktop"
  install -Dm644 "${appdir}/usr/share/icons/hicolor/512x512/apps/org.snmpb.SnmpB.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/org.snmpb.SnmpB.png"
  install -Dm644 "${appdir}/usr/share/icons/hicolor/scalable/apps/org.snmpb.SnmpB.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/org.snmpb.SnmpB.svg"
  for size in 16 22 24 32 48 64 128 256; do
    install -d "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps"
    rsvg-convert -w "${size}" -h "${size}" \
      "${appdir}/usr/share/icons/hicolor/scalable/apps/org.snmpb.SnmpB.svg" \
      -o "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/org.snmpb.SnmpB.png"
  done
  install -Dm644 "${appdir}/usr/share/metainfo/org.snmpb.SnmpB.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/org.snmpb.SnmpB.metainfo.xml"
  install -Dm644 "${appdir}/usr/share/mime/packages/org.snmpb.SnmpB.mime.xml" \
    "${pkgdir}/usr/share/mime/packages/org.snmpb.SnmpB.mime.xml"
  install -Dm644 "${appdir}/usr/share/man/man1/snmpb.1" \
    "${pkgdir}/usr/share/man/man1/snmpb.1"

  install -Dm644 "${appdir}/usr/share/doc/SnmpB/LICENSE.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  for f in "${appdir}"/usr/share/doc/SnmpB/licenses/*; do
    install -Dm644 "$f" "${pkgdir}/usr/share/licenses/${pkgname}/$(basename "$f")"
  done

  install -d "${pkgdir}/usr/share/doc/${pkgname}"
  cp -a "${appdir}/usr/share/doc/." "${pkgdir}/usr/share/doc/${pkgname}/"
}

# vim: ts=2 sw=2 et:
