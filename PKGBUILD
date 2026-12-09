# Maintainer: shuhai <shuhai at aur dot archlinux dot org>
pkgname=zerror-bin
pkgver=2.3.1
pkgrel=1
pkgdesc="Tauri + Vue based AI question bank app with OCS, custom AI providers and models"
arch=('x86_64')
url="https://app.zerror.cc"
license=('MIT')
depends=(
  'gtk3'
  'webkit2gtk-4.1'
  'libayatana-appindicator'
  'libsecret'
  'openssl'
  'cairo'
  'pango'
  'gdk-pixbuf2'
  'glib2'
  'libsoup3'
  'hicolor-icon-theme'
)
provides=('zerror')
conflicts=('zerror')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.AppImage::https://github.com/Miaozeqiu/ZError/releases/download/v${pkgver}/ZError_${pkgver}_amd64.AppImage"
        "zerror.desktop")
sha256sums=('9a0b24268aa49df0d46e7ba4f192d4eb0b050cb06349f3c754189237ae31105b'
            'SKIP')

prepare() {
  chmod +x "${srcdir}/${pkgname}-${pkgver}.AppImage"
  # Extract bundled icon/desktop assets from the AppImage
  ( cd "${srcdir}" && "${srcdir}/${pkgname}-${pkgver}.AppImage" --appimage-extract >/dev/null )
}

package() {
  install -d "${pkgdir}/opt/${pkgname}"
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}.AppImage" \
    "${pkgdir}/opt/${pkgname}/${pkgname}.AppImage"

  # Launcher wrapper so the app is available as `zerror` in PATH
  install -d "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/zerror" <<'EOF'
#!/bin/sh
exec /opt/zerror-bin/zerror-bin.AppImage "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/zerror"

  # Desktop entry
  install -Dm644 "${srcdir}/zerror.desktop" \
    "${pkgdir}/usr/share/applications/zerror.desktop"

  # Icon, extracted from the AppImage in prepare()
  install -Dm644 "${srcdir}/squashfs-root/zerror.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/zerror.png"
}
