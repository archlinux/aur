# Maintainer: so5iso4ka <so5iso4ka@icloud.com>
# Contributor: MiguVT <contacto@miguvt.com>
pkgname=freesmlauncher-bin
pkgver=3.0.0
pkgrel=1
pkgdesc="Minecraft launcher with offline accounts support (binary release)"
arch=(x86_64 aarch64)
url='https://freesmlauncher.org/'
license=('GPL-3.0-only AND LGPL-3.0-or-later AND LGPL-2.0-or-later AND Apache-2.0 AND MIT AND LicenseRef-Batch AND OFL-1.1')
depends=(
  fuse2
  hicolor-icon-theme
  java-runtime
  zlib
)
provides=(freesmlauncher)
conflicts=(freesmlauncher)
options=(!strip)
source_x86_64=("$pkgname-$pkgver-x86_64.AppImage::https://github.com/FreesmTeam/FreesmLauncher/releases/download/$pkgver/FreesmLauncher-Linux-x86_64.AppImage")
source_aarch64=("$pkgname-$pkgver-aarch64.AppImage::https://github.com/FreesmTeam/FreesmLauncher/releases/download/$pkgver/FreesmLauncher-Linux-aarch64.AppImage")
sha256sums_x86_64=('c03a5f11f544184c3a796dbb9aab363326f2cf0df4d4357167cee35dc2a71745')
sha256sums_aarch64=('a576bea73032dd3f23fb7bf8e001e382eb313d46fb3e3326f90c0c8a69216858')
noextract=("$pkgname-$pkgver-x86_64.AppImage" "$pkgname-$pkgver-aarch64.AppImage")

prepare() {
  chmod +x "$pkgname-$pkgver-$CARCH.AppImage"
  ./"$pkgname-$pkgver-$CARCH.AppImage" --appimage-extract >/dev/null
}

package() {
  cd squashfs-root

  # Install the application to /opt
  install -dm755 "$pkgdir/opt/freesmlauncher"
  cp -r bin shared etc "$pkgdir/opt/freesmlauncher/"

  # Install FreesmLauncher data files (JavaCheck.jar, etc.)
  install -dm755 "$pkgdir/opt/freesmlauncher/share"
  cp -r share/FreesmLauncher "$pkgdir/opt/freesmlauncher/share/"

  # Create wrapper script
  install -dm755 "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/freesmlauncher" <<'EOF'
#!/bin/bash
cd /opt/freesmlauncher
exec ./bin/freesmlauncher "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/freesmlauncher"

  # Install desktop file
  install -Dm644 share/applications/org.freesmlauncher.FreesmLauncher.desktop \
    "$pkgdir/usr/share/applications/org.freesmlauncher.FreesmLauncher.desktop"

  # Install icons
  install -Dm644 share/icons/hicolor/256x256/apps/org.freesmlauncher.FreesmLauncher.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/org.freesmlauncher.FreesmLauncher.png"

  install -Dm644 share/icons/hicolor/scalable/apps/org.freesmlauncher.FreesmLauncher.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/org.freesmlauncher.FreesmLauncher.svg"

  # Install metainfo
  install -Dm644 share/metainfo/org.freesmlauncher.FreesmLauncher.metainfo.xml \
    "$pkgdir/usr/share/metainfo/org.freesmlauncher.FreesmLauncher.metainfo.xml"

  # Install mime type file with renamed package
  install -Dm644 share/mime/packages/org.freesmlauncher.FreesmLauncher.xml \
  "$pkgdir/usr/share/mime/packages/org.freesmlauncher.FreesmLauncher.xml"
}

# vim:set ts=2 sw=2 et:
