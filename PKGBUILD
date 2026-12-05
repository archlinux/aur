# Maintainer: Bryan Rafael <brthy467@gmail.com>

pkgname=synca-bin
pkgver=1.0.1
pkgrel=1
pkgdesc="Simple, lightweight, open source file synchronization client (prebuilt AppImage)"
arch=('x86_64')
url="https://github.com/bryanrafaelbueno/Synca"
license=('MIT')
depends=('glibc' 'zlib')
optdepends=('fuse2: for running the AppImage directly')
provides=('synca')
conflicts=('synca')
options=(!strip)

_appimage="Synca-x86_64.AppImage"

source=(
  "$_appimage::https://github.com/bryanrafaelbueno/Synca/releases/download/v$pkgver/$_appimage"
)
sha256sums=('ea8d52c960d32589bbc5c07b914aa6d8a5dde5d38deaacaa370605f636930f27')

prepare() {
  cd "$srcdir"

  chmod +x "$_appimage"

  # Extract only to access the desktop file, icons and license.
  "./$_appimage" --appimage-extract >/dev/null
}

package() {
  cd "$srcdir"

  # Install the AppImage itself.
  install -Dm755 "$_appimage" \
    "$pkgdir/usr/lib/synca/synca.AppImage"

  # Wrapper so the app is available as `synca` on PATH.
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/synca" << 'EOF'
#!/bin/sh
exec /usr/lib/synca/synca.AppImage "$@"
EOF

  # Reuse the desktop entry shipped inside the AppImage when present.
  desktop_file="$(find squashfs-root -name '*.desktop' -print -quit)"
  if [ -n "$desktop_file" ]; then
    sed -i 's|^Exec=.*|Exec=synca|' "$desktop_file"
    sed -i 's|^Icon=.*|Icon=synca|' "$desktop_file"
    install -Dm644 "$desktop_file" \
      "$pkgdir/usr/share/applications/synca.desktop"
  else
    install -Dm644 /dev/stdin \
      "$pkgdir/usr/share/applications/synca.desktop" << 'EOF'
[Desktop Entry]
Name=Synca
Comment=Lightweight Google Drive sync client
Exec=synca
Icon=synca
Terminal=false
Type=Application
Categories=Utility;Network;
StartupWMClass=synca
EOF
  fi

  # Icons.
  for size in 32 64 128 256 512; do
    icon_path="$srcdir/squashfs-root/usr/share/icons/hicolor/${size}x${size}/apps/synca.png"
    if [ -f "$icon_path" ]; then
      install -Dm644 "$icon_path" \
        "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/synca.png"
    fi
  done

  # License.
  if [ -f "$srcdir/squashfs-root/usr/share/licenses/synca/LICENSE" ]; then
    install -Dm644 "$srcdir/squashfs-root/usr/share/licenses/synca/LICENSE" \
      "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  elif [ -f "$srcdir/squashfs-root/LICENSE" ]; then
    install -Dm644 "$srcdir/squashfs-root/LICENSE" \
      "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
