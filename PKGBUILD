# Maintainer: Alex S. <shantanna_at_hotmail_dot_com>

pkgname=americas-army-2.5
_pkgname=AA25Assist
pkgver=0.9.0.beta.109
pkgrel=1
pkgdesc="America's Army 2.5 Assist — launcher for downloading, installing and playing AA 2.5"
arch=('x86_64')
groups=("games")
url="https://github.com/AAO25/25assist-launcher-releases"
license=('EULA - ARMY GAME LICENSING AGREEMENT')
depends=('gcc-libs' 'fontconfig' 'freetype2' 'expat' 'bzip2' 'brotli' 'libpng')
options=(!strip)
_appimage="AA25Assist-beta-linux.AppImage"
_tagver="${pkgver/.beta./-beta.}"
source=("${_appimage}::https://github.com/AAO25/25assist-launcher-releases/releases/download/v${_tagver}/${_appimage}")
sha256sums=('76aeb0f8adc10cfb2623e88e678e6d3080c7b724482b0aa5037da49b1ade74ce')

prepare() {
  cd "${srcdir}"
  chmod +x "${_appimage}"
  "./${_appimage}" --appimage-extract >/dev/null 2>&1
}

package() {
  cd "${srcdir}"

  install -d "${pkgdir}/opt/${_pkgname}"
  cp -a squashfs-root/. "${pkgdir}/opt/${_pkgname}/"
  chmod -R a+rX "${pkgdir}/opt/${_pkgname}"

  # The AppImage's AppRun put usr/bin on PATH and exec'd the launcher named in
  # the .desktop file; replicate that for the installed copy.
  install -d "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/AA25Assist" <<'EOF'
#!/bin/sh
export PATH="/opt/AA25Assist/usr/bin${PATH:+:$PATH}"
exec /opt/AA25Assist/usr/bin/25Assist.Launcher "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/AA25Assist"

  install -Dm644 squashfs-root/usr/share/icons/hicolor/scalable/apps/AA25Assist.png \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/AA25Assist.png"

  # Desktop entry from the AppImage, Exec pointed at the wrapper, AppImage
  # version marker dropped.
  install -d "${pkgdir}/usr/share/applications"
  sed -e 's|^Exec=.*|Exec=AA25Assist|' -e '/^X-AppImage-Version=/d' \
    squashfs-root/AA25Assist.desktop > "${pkgdir}/usr/share/applications/AA25Assist.desktop"
  chmod 644 "${pkgdir}/usr/share/applications/AA25Assist.desktop"
}