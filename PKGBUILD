# Maintainer: kukapu <susokukapu@gmail.com>
#
# Binary package for AudiblePort (Tauri desktop app).
# - x86_64: downloads the official prebuilt AppImage, extracts it, and drops
#   the Ubuntu-bundled WebKit so the app runs against Arch system
#   WebKitGTK/GTK/Mesa (the Ubuntu WebKit causes a black window +
#   "Could not create default EGL display: EGL_BAD_PARAMETER" on Arch/Omarchy).
# - aarch64: downloads the official prebuilt native .deb (built on Ubuntu 22.04
#   arm64 with 64 KiB ELF alignment for 16 KiB Apple Silicon / Asahi / Omarchy
#   kernels), extracts it with bsdtar without executing foreign binaries, and
#   runs directly against Arch system WebKitGTK/GTK/Mesa/GStreamer.

pkgname=audibleport-bin
pkgver=1.3.2
pkgrel=1
pkgdesc="Download and convert Audible audiobooks locally"
arch=('x86_64' 'aarch64')
url="https://audibleport.com"
license=('LicenseRef-Proprietary')
depends=(
  'webkit2gtk-4.1'
  'gtk3'
  'libsoup3'
  'gstreamer'
  'gst-plugins-base'
  'gst-plugins-good'
  'gst-plugins-bad'
  'gst-libav'
  'openssl'
  'hicolor-icon-theme'
  'zlib'
  'dbus'
  'org.freedesktop.secrets'
)
provides=('audibleport')
conflicts=('audibleport')
options=('!strip' '!debug')
noextract=(
  "AudiblePort-${pkgver}-linux-x64.AppImage"
  "AudiblePort-${pkgver}-linux-arm64.deb"
)
source=(
  "audibleport.desktop"
  "audibleport.png"
  "LICENSE"
)
source_x86_64=(
  "AudiblePort-${pkgver}-linux-x64.AppImage::https://downloads.audibleport.com/v${pkgver}/AudiblePort-linux-x64.AppImage"
)
source_aarch64=(
  "AudiblePort-${pkgver}-linux-arm64.deb::https://downloads.audibleport.com/v${pkgver}/AudiblePort-linux-arm64.deb"
)
sha256sums=(
  'd7afd4229854d68a47e0cdadbbf4cd44a2cbef90b4104e30800557f6846cd3a0'
  'f306dfb5d537724f15d2af8c2bd81d8bf666c85c45e20aea6e8fb9cda2f4881e'
  'ab768f90de1bebd36122c52dce48305f9191660e017772cf7d852de9a6376594'
)
sha256sums_x86_64=(
  '5ea922c5b968897f9fa4c6c2c51269df6a7c9a5074056fa8496eda30fbbd5513'
)
sha256sums_aarch64=(
  '406d81c23ef325ff805d1b503208b5e4d1013355a51131f66fac8b7375d450cb'
)

prepare() {
  cd "${srcdir}"
  if [ "${CARCH}" = "x86_64" ]; then
    chmod +x "${srcdir}/AudiblePort-${pkgver}-linux-x64.AppImage"
    rm -rf squashfs-root
    "./AudiblePort-${pkgver}-linux-x64.AppImage" --appimage-extract

    # Drop Ubuntu-bundled WebKit so the app uses Arch webkit2gtk-4.1 + system Mesa.
    rm -f squashfs-root/usr/lib/libwebkit2gtk-4.1.so*
    rm -f squashfs-root/usr/lib/libjavascriptcoregtk-4.1.so*
    rm -rf squashfs-root/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1
  elif [ "${CARCH}" = "aarch64" ]; then
    rm -rf deb-ar deb-root
    mkdir -p deb-ar deb-root
    bsdtar -xf "${srcdir}/AudiblePort-${pkgver}-linux-arm64.deb" -C deb-ar
    data_tar="$(find deb-ar -maxdepth 1 -type f -name 'data.tar.*' | head -1)"
    if [ -z "${data_tar}" ]; then
      echo "audibleport-bin: missing data.tar.* inside .deb" >&2
      return 1
    fi
    bsdtar -xf "${data_tar}" -C deb-root
  else
    echo "audibleport-bin: unsupported architecture ${CARCH}" >&2
    return 1
  fi
}

package() {
  install -d "${pkgdir}/opt/audibleport"
  if [ "${CARCH}" = "x86_64" ]; then
    cp -a "${srcdir}/squashfs-root/." "${pkgdir}/opt/audibleport/"
  else
    install -d "${pkgdir}/opt/audibleport/usr/bin" "${pkgdir}/opt/audibleport/usr/lib"
    cp -a "${srcdir}/deb-root/usr/bin/audibleport" "${pkgdir}/opt/audibleport/usr/bin/audibleport"
    cp -a "${srcdir}/deb-root/usr/lib/AudiblePort" "${pkgdir}/opt/audibleport/usr/lib/"
  fi

  # AppImage/deb payloads may carry writable schemas/docs or unreadable helpers.
  chmod -R a+rX,go-w "${pkgdir}/opt/audibleport"

  # Keep the main binary and bundled resources (ffmpeg/ffprobe) executable.
  chmod 755 "${pkgdir}/opt/audibleport/usr/bin/audibleport"
  find "${pkgdir}/opt/audibleport" -type f \( -name ffmpeg -o -name ffprobe \) -exec chmod 755 {} +
  if [ "${CARCH}" = "aarch64" ]; then
    for tool in ffmpeg ffprobe; do
      test -x "${pkgdir}/opt/audibleport/usr/lib/AudiblePort/_up_/resources/ffmpeg/aarch64-unknown-linux-gnu/${tool}"
    done
  fi

  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/audibleport" <<'EOF'
#!/bin/sh
APPDIR="/opt/audibleport"
BIN="${APPDIR}/usr/bin/audibleport"

if [ ! -x "$BIN" ]; then
  echo "audibleport: missing $BIN" >&2
  exit 1
fi

# Prefer Arch system libraries (WebKit/GTK/GLib/Mesa/GStreamer) over any
# Ubuntu copies still present in the extracted AppImage tree. Without this,
# WebKit dies with: Could not create default EGL display: EGL_BAD_PARAMETER
export LD_LIBRARY_PATH="/usr/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

# Extra safety on Wayland + DMA-BUF (Intel/NVIDIA/AMD/Apple Silicon).
export WEBKIT_DISABLE_DMABUF_RENDERER="${WEBKIT_DISABLE_DMABUF_RENDERER:-1}"

exec "$BIN" "$@"
EOF

  install -Dm644 "${srcdir}/audibleport.desktop" \
    "${pkgdir}/usr/share/applications/audibleport.desktop"

  install -Dm644 "${srcdir}/audibleport.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/audibleport.png"

  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
