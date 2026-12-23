# Maintainer: Alex S. <shantanna_at_hotmail_dot_com>

pkgname=freellmapi-desktop-bin
pkgver=0.16.83
pkgrel=1
pkgdesc="FreeLLMAPI menu-bar app — local OpenAI-compatible LLM router"
arch=('x86_64')
url="https://github.com/tashfeenahmed/freellmapi"
license=('MIT')
depends=(
  'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'gcc-libs' 'glib2' 'glibc'
  'gtk3' 'hicolor-icon-theme' 'libcups' 'libnotify' 'libsecret' 'libx11' 'libxcb'
  'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr'
  'mesa' 'nspr' 'nss' 'pango' 'systemd-libs' 'xdg-utils'
)
options=(!strip)
_appdeb="freellmapi-desktop_${pkgver}_amd64.deb"

source=(
  "${_appdeb}::https://github.com/tashfeenahmed/freellmapi/releases/download/v${pkgver}/${_appdeb}"
  "LICENSE::https://raw.githubusercontent.com/tashfeenahmed/freellmapi/v${pkgver}/LICENSE"
)
noextract=("${_appdeb}")
sha256sums=('e60c7032621c43ab28cf7dda520c1863b0d17b9fe6b0ba8177b0cfd0ab170ebe'
            'd32d45dfea4847f158db264ae8afb67f1a390e4f28cf18bf088a564f44c7f0b9')

prepare() {
  cd "${srcdir}"
  bsdtar -xf "${_appdeb}" data.tar.xz
  bsdtar -xf data.tar.xz
}

package() {
  cd "${srcdir}"

  install -d "${pkgdir}/opt/${pkgname}"
  cp -a opt/FreeLLMAPI/. "${pkgdir}/opt/${pkgname}/"
  chmod -R a+rX "${pkgdir}/opt/${pkgname}"
  chmod 4755 "${pkgdir}/opt/${pkgname}/chrome-sandbox"

  install -d "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/freellmapi-desktop" <<'EOF'
#!/bin/sh
unset APPIMAGE
exec /opt/freellmapi-desktop-bin/freellmapi-desktop "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/freellmapi-desktop"

  install -d "${pkgdir}/usr/share/applications"
  sed 's|^Exec=.*|Exec=freellmapi-desktop %U|' \
    usr/share/applications/freellmapi-desktop.desktop \
    > "${pkgdir}/usr/share/applications/freellmapi-desktop.desktop"
  chmod 644 "${pkgdir}/usr/share/applications/freellmapi-desktop.desktop"

  install -Dm644 usr/share/icons/hicolor/1024x1024/apps/freellmapi-desktop.png \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/freellmapi-desktop.png"
  install -Dm644 usr/share/icons/hicolor/1024x1024/apps/freellmapi-desktop.png \
    "${pkgdir}/usr/share/pixmaps/freellmapi-desktop.png"

  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
