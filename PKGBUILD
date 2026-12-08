# Maintainer: f4iey <jules@f4iey.fr>

pkgname=wfview-bin
pkgver=3.0
pkgrel=1
pkgdesc="Interface for Icom transceivers - binary version"
arch=('x86_64' 'aarch64')
url="https://wfview.org/"
license=('GPL-3.0-only')
depends=('hicolor-icon-theme')
optdepends=('pipewire: PipeWire audio backend')
provides=('wfview')
conflicts=('wfview')
options=('!debug')

if [ "$CARCH" = "x86_64" ]; then
  _installer="wfview-linux-installer.sh"
  sha256sums=('ba118bc4521dfe9f56e5eb3ac29ab48ac3dbc78066fc8da3df02cfc682a85ec3')
elif [ "$CARCH" = "aarch64" ]; then
  _installer="wfview-linux-arm64-installer.sh"
  sha256sums=('c21b7d602aae8767f9cdd3913c30103dbd1849c3afb75bd36cd1a8cda1408af9')
fi

source=("${_installer}::https://github.com/wf-group/wfview/releases/download/v${pkgver}/${_installer}")

prepare() {
  rm -rf "$srcdir/payload"
  sh "$srcdir/${_installer}" --noexec --nox11 --target "$srcdir/payload"

  cd "$srcdir/payload"
  rm -rf squashfs-root
  ./wfview.AppImage --appimage-extract > /dev/null
}

package() {
  # Self-contained AppDir, installed like other bundled applications.
  install -d "$pkgdir/opt"
  cp -a "$srcdir/payload/squashfs-root" "$pkgdir/opt/wfview"

  # Normalise permissions of the extracted AppImage.
  find "$pkgdir/opt/wfview" -type d -exec chmod 755 {} +
  find "$pkgdir/opt/wfview" -type f -exec chmod 644 {} +
  chmod 755 "$pkgdir/opt/wfview/usr/bin/wfview"

  # Launcher.
  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/wfview" << 'EOF'
#!/bin/sh
exec /opt/wfview/usr/bin/wfview "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/wfview"

  # Desktop integration.
  install -Dm644 "$srcdir/payload/wfview.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/wfview.png"
  install -Dm644 "$srcdir/payload/org.wfview.wfview.metainfo.xml" \
    "$pkgdir/usr/share/metainfo/org.wfview.wfview.metainfo.xml"
  install -Dm644 "$srcdir/payload/wfview.desktop" \
    "$pkgdir/usr/share/applications/wfview.desktop"

  # Rig definitions (compile-time path used by the binary).
  install -d "$pkgdir/usr/share/wfview/rigs"
  cp "$srcdir/payload/rigs/"* "$pkgdir/usr/share/wfview/rigs/"
}
