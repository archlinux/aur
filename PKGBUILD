# Maintainer: Alex S. <shantanna_at_hotmail_dot_com>

pkgname=rakazo-desktop-bin
pkgver=0.24.0
pkgrel=1
pkgdesc="Rakazo — open-source self-hosted AI agent app (desktop client)"
arch=('x86_64')
url="https://github.com/elie222/rakazo"
license=('Apache-2.0')
depends=('gtk3' 'nss' 'alsa-lib' 'libxtst' 'libxss' 'libxrandr' 'libxkbcommon'
         'mesa' 'libdrm' 'cups' 'pango' 'cairo' 'expat')
provides=('rakazo')
conflicts=('rakazo-bin' 'rakazo-git')
options=(!strip)
_appimage="Rakazo-${pkgver}.AppImage"

source=("${_appimage}::https://github.com/elie222/rakazo/releases/download/v${pkgver}/${_appimage}"
        "LICENSE::https://raw.githubusercontent.com/elie222/rakazo/v${pkgver}/LICENSE")
sha256sums=('8ce76864a46feebb404a384be0d9bbd03593ce812c7b1e63efdc93bab1aaa9c5'
            'b9738182c46747cb7cd36cad62d55c8922ca8d0029df280d3d73bb3c95d34935')

prepare() {
  cd "${srcdir}"
  chmod +x "${_appimage}"
  "./${_appimage}" --appimage-extract >/dev/null 2>&1
}

package() {
  cd "${srcdir}"

  install -d "${pkgdir}/opt/${pkgname}"
  cp -a squashfs-root/. "${pkgdir}/opt/${pkgname}/"
  chmod -R a+rX "${pkgdir}/opt/${pkgname}"

  install -d "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/rakazo" <<'EOF'
#!/bin/sh
# Same environment the AppImage's AppRun sets up, now that it is installed.
export LD_LIBRARY_PATH="/opt/rakazo-desktop-bin/usr/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec /opt/rakazo-desktop-bin/rakazo --no-sandbox "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/rakazo"

  install -d "${pkgdir}/usr/share/applications"
  sed 's|^Exec=.*|Exec=rakazo %U|' squashfs-root/rakazo.desktop \
    > "${pkgdir}/usr/share/applications/rakazo.desktop"
  chmod 644 "${pkgdir}/usr/share/applications/rakazo.desktop"

  install -Dm644 squashfs-root/usr/share/icons/hicolor/1024x1024/apps/rakazo.png \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/rakazo.png"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 squashfs-root/LICENSE.electron.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
}
