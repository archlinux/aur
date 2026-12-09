# Maintainer: shuhai <shuhai at nako dot foo>
pkgname=zerror-bin
pkgver=2.3.1
pkgrel=2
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
optdepends=('fuse2: run via FUSE mount instead of extracting each launch')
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

  # Launcher wrapper so the app is available as `zerror` in PATH.
  # Handles two known Tauri AppImage issues on Linux:
  #  1. The bundle ships an outdated libwayland-client which crashes WebKitGTK
  #     with "EGL_BAD_PARAMETER" on Wayland -> LD_PRELOAD the host's library.
  #  2. FUSE may be unavailable -> fall back to --appimage-extract-and-run.
  install -d "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/zerror" <<'EOF'
#!/bin/sh
APPIMAGE=/opt/zerror-bin/zerror-bin.AppImage

# Fix WebKitGTK EGL crash on Wayland caused by the bundled libwayland-client.
if [ -z "${LD_PRELOAD:-}" ]; then
  for lib in \
    /usr/lib/libwayland-client.so.0 \
    /usr/lib64/libwayland-client.so.0 \
    /usr/lib/x86_64-linux-gnu/libwayland-client.so.0; do
    if [ -e "$lib" ]; then
      export LD_PRELOAD="$lib"
      break
    fi
  done
fi

if [ -e /dev/fuse ] && ldconfig -p 2>/dev/null | grep -q 'libfuse\.so\.2'; then
  exec "$APPIMAGE" "$@"
else
  exec "$APPIMAGE" --appimage-extract-and-run "$@"
fi
EOF
  chmod 755 "${pkgdir}/usr/bin/zerror"

  # Desktop entry
  install -Dm644 "${srcdir}/zerror.desktop" \
    "${pkgdir}/usr/share/applications/zerror.desktop"

  # Icon, extracted from the AppImage in prepare()
  install -Dm644 "${srcdir}/squashfs-root/zerror.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/zerror.png"
}
