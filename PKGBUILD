# Maintainer: OpenMoka Contributors
pkgname=openmoka
pkgver=1.8.1
pkgrel=1
pkgdesc="Open-source desktop focus cat companion and distraction guard"
arch=('x86_64')
url="https://github.com/rebizzz/openmoka"
license=('AGPL-3.0-only')
depends=(
  'gtk3'
  'webkit2gtk-4.1'
  'libayatana-appindicator'
  'gtk-layer-shell'
  'alsa-lib'
  'libx11'
  'libxtst'
  'libxi'
  'librsvg'
  'glib-networking'
  'gstreamer'
  'gst-plugins-base-libs'
  'openssl'
)
optdepends=(
  'xdotool: X11 active window tab closing fallback'
  'wtype: Wayland virtual keyboard tab closing'
  'ydotool: compositor-agnostic uinput tab closing'
  'kdotool: KDE Plasma Wayland active window detection'
)
makedepends=('zstd')
source=("openmoka-1.8.1-linux-x86_64.tar.zst::https://github.com/rebizzz/openmoka/releases/download/v1.8.1/openmoka-1.8.1-linux-x86_64.tar.zst")
noextract=("openmoka-1.8.1-linux-x86_64.tar.zst")
# Replaced with the pinned release asset's SHA-256 by .github/workflows/aur-publish.yml.
sha256sums=('961ce88dee1f469476863b1df2bd9849d00479931c41aad9903334dd8fc3fdbc')

package() {
  local archive="${srcdir}/openmoka-${pkgver}-linux-x86_64.tar.zst"
  local work="${srcdir}/pkgroot"
  rm -rf "$work"
  mkdir -p "$work"
  zstd -dc "$archive" | tar -xf - -C "$work"
  local bundle
  bundle="$(find "$work" -maxdepth 1 -type d -name 'openmoka-*-linux-*' | head -n1)"
  if [ -z "$bundle" ]; then
    echo "error: prebuilt archive did not contain an OpenMoka bundle" >&2
    exit 1
  fi
  install -Dm755 "$bundle/openmoka" "${pkgdir}/usr/bin/openmoka"
  install -Dm644 "$bundle/openmoka.desktop" "${pkgdir}/usr/share/applications/openmoka.desktop"
  install -Dm644 "$bundle/org.openmoka.desktop.metainfo.xml" "${pkgdir}/usr/share/metainfo/org.openmoka.desktop.metainfo.xml"
  install -Dm644 "$bundle/openmoka.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/openmoka.svg"
  install -Dm644 "$bundle/openmoka.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/openmoka.png"
  install -Dm644 "$bundle/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "$bundle/NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
