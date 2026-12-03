# Maintainer: TheWeirdDev
pkgname=apk-preview
pkgver=2.0.1
pkgrel=1
pkgdesc="GTK4/libadwaita inspector for Android APK packages: overview, permissions, contents, ADB install and thumbnails"
arch=('any')
url='https://github.com/TheWeirdDev/apk-preview'
license=('MIT')
depends=(
  'gtk4'
  'libadwaita'
  'python'
  'python-gobject'
  'python-pyaxmlparser'
)
optdepends=(
  'android-tools: install packages on connected phones (ADB)'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('fab9dfa3f520ff41ffde1df20de653cd6224a8205d20a154e87aed69d5bb11d3')

check() {
  cd "$pkgname-$pkgver"
  python3 -I test_apkpreview.py
}

package() {
  cd "$pkgname-$pkgver"

  # Both executables import the shared utils module from their own
  # directory, so the Python files live in a private module dir and
  # /usr/bin only gets thin wrappers.
  local libdir="$pkgdir/usr/share/apk-preview"
  install -Dm644 apk_preview.py  "$libdir/apk_preview.py"
  install -Dm644 utils.py        "$libdir/utils.py"
  install -Dm755 apk-thumbnailer "$libdir/apk-thumbnailer"

  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/apk-preview" <<'EOF'
#!/bin/sh
exec python3 -I /usr/share/apk-preview/apk_preview.py "$@"
EOF
  cat > "$pkgdir/usr/bin/apk-thumbnailer" <<'EOF'
#!/bin/sh
exec python3 -I /usr/share/apk-preview/apk-thumbnailer "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/apk-preview" "$pkgdir/usr/bin/apk-thumbnailer"

  install -Dm644 data/io.github.apkpreview.desktop \
    "$pkgdir/usr/share/applications/io.github.apkpreview.desktop"
  install -Dm644 data/io.github.apkpreview.metainfo.xml \
    "$pkgdir/usr/share/metainfo/io.github.apkpreview.metainfo.xml"
  install -Dm644 data/io.github.apkpreview.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.apkpreview.svg"
  install -Dm644 data/apk.thumbnailer \
    "$pkgdir/usr/share/thumbnailers/apk.thumbnailer"
  install -Dm644 data/man/apk-preview.1 \
    "$pkgdir/usr/share/man/man1/apk-preview.1"
  install -Dm644 data/man/apk-thumbnailer.1 \
    "$pkgdir/usr/share/man/man1/apk-thumbnailer.1"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
