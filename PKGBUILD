# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=bb-desktop-bin
pkgver=0.52.0
pkgrel=1
pkgdesc='Agentic IDE for orchestrating coding agents (official AppImage)'
arch=('x86_64')
url='https://github.com/get-bb/bb'
license=('MIT')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'bash'
  'cairo'
  'dbus'
  'expat'
  'gdk-pixbuf2'
  'git'
  'glib2'
  'glibc'
  'gtk3'
  'libcups'
  'libgcc'
  'libnotify'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
  'xdg-utils'
)
makedepends=('squashfs-tools')
optdepends=(
  'libappindicator: system tray integration'
  'xdg-desktop-portal: desktop integration on Wayland'
)
provides=("bb-desktop=${pkgver}")
conflicts=('bb-desktop')
options=(
  '!debug'
  '!strip'
)
noextract=("bb-${pkgver}-x86_64.AppImage")
source=(
  "bb-${pkgver}-x86_64.AppImage::https://github.com/get-bb/bb/releases/download/desktop-v${pkgver}/bb-${pkgver}-x86_64.AppImage"
  "bb-desktop-${pkgver}-LICENSE::https://raw.githubusercontent.com/get-bb/bb/desktop-v${pkgver}/LICENSE"
)
sha256sums=(
  '0af5d80067a4ff667a585893dde7cf04a02b620edd732e186ec497d79a06cc87'
  'd10816aa30183af920bdd789a81b16847bcf3e287e1b3419dd7d85f6e3e8e7b0'
)
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:gf6c2f7gawfdjl7uge56qqdd/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

package() {
  set -o pipefail
  local NAME="$pkgname"
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local APPIMAGE="$SRCDIR/bb-$VER-x86_64.AppImage"
  local LIC="$SRCDIR/bb-desktop-$VER-LICENSE"
  local OFFSET
  OFFSET="$(readelf -h "$APPIMAGE" | awk '/Start of section headers:/{o=$5} /Size of section headers:/{s=$5} /Number of section headers:/{n=$5} END{print o + s * n}')"
  test -n "$OFFSET"
  install -d "$PKGDIR/opt"
  unsquashfs -q -n -o "$OFFSET" -d "$PKGDIR/opt/bb-desktop" "$APPIMAGE"
  test -x "$PKGDIR/opt/bb-desktop/bb"
  test -f "$PKGDIR/opt/bb-desktop/chrome-sandbox"
  chmod -R "u=rwX,go=rX" "$PKGDIR/opt/bb-desktop"
  chmod 4755 "$PKGDIR/opt/bb-desktop/chrome-sandbox"
  install -d "$PKGDIR/usr/bin"
  install -Dm755 /dev/stdin "$PKGDIR/usr/bin/bb-desktop" <<'KBUILD_EOF'
#!/bin/sh
exec /opt/bb-desktop/bb "$@"
KBUILD_EOF
  install -Dm644 "$PKGDIR/opt/bb-desktop/bb.png" "$PKGDIR/usr/share/pixmaps/bb-desktop.png"
  install -Dm644 "$PKGDIR/opt/bb-desktop/bb.desktop" "$PKGDIR/usr/share/applications/bb-desktop.desktop"
  sed -i -e 's|^Exec=.*|Exec=bb-desktop %U|' -e 's|^Icon=.*|Icon=bb-desktop|' -e '/^X-AppImage-Version=/d' "$PKGDIR/usr/share/applications/bb-desktop.desktop"
  install -Dm644 "$LIC" "$PKGDIR/usr/share/licenses/$NAME/LICENSE"
  install -Dm644 "$PKGDIR/opt/bb-desktop/LICENSE.electron.txt" "$PKGDIR/usr/share/licenses/$NAME/LICENSE.electron.txt"
  install -Dm644 "$PKGDIR/opt/bb-desktop/LICENSES.chromium.html" "$PKGDIR/usr/share/licenses/$NAME/LICENSES.chromium.html"
}
