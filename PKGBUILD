# Maintainer: Thiago Bernardes (tbernardes83)
pkgname=presenconvert
pkgver=1.0.0rc6
pkgrel=1
pkgdesc='PresenConvert: local converter for supported portable Prezi Classic presentations'
arch=('any')
url='https://github.com/tbernardes83/presenconvert-release'
_tag='v1.0.0-rc.6'
license=('MIT')
provides=("prezi-converter=$pkgver")
conflicts=('prezi-converter')
depends=('python' 'pyside6' 'qt6-svg' 'python-pillow>=13.0.0' 'python-cairosvg' 'python-defusedxml' 'python-reportlab' 'python-shapely>=2.0' 'python-numpy' 'cairo' 'libarchive' 'ffmpeg' 'ttf-dejavu')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('df0c9320b87a2ddf8f6a3a489589bfcc112a24846ea8d6453319559c6a7d640e')

check() {
  cd "$srcdir/presenconvert-release-1.0.0-rc.6"
  python -m unittest -q test_desktop_backend test_selective test_portable test_glyph_rendering test_vector_repair test_security test_profile test_optimization test_parallel test_maintenance test_decoder_inventory test_decoder_policy test_visual_regression
  local testhome
  testhome=$(mktemp -d)
  local rc=0
  HOME="$testhome" XDG_CONFIG_HOME="$testhome/config" XDG_DATA_HOME="$testhome/data" XDG_STATE_HOME="$testhome/state" QT_QPA_PLATFORM=offscreen python portable_main.py --self-test || rc=$?
  rm -rf -- "$testhome"
  return "$rc"
}

package() {
  cd "$srcdir/presenconvert-release-1.0.0-rc.6"
  local app="$pkgdir/usr/lib/$pkgname"
  install -dm755 "$app" "$pkgdir/usr/bin"
  install -m644 converter.py export_pdf.py media_export.py render_swf.py swfinfo.py \
    desktop_backend.py gui.py visual_assets.py app_support.py portable_main.py portable_runtime.py vector_repair.py security_limits.py prezi_profile.py benchmark.py html_export.py parallel_tasks.py pdf_png.py \
    template.html presenconvert.svg "$app/"
  printf '%s\n' '#!/bin/sh' 'exec /usr/bin/python /usr/lib/presenconvert/portable_main.py "$@"' > "$pkgdir/usr/bin/presenconvert"
  printf '%s\n' '#!/bin/sh' 'exec /usr/bin/python /usr/lib/presenconvert/benchmark.py "$@"' > "$pkgdir/usr/bin/presenconvert-benchmark"
  chmod 755 "$pkgdir/usr/bin/"{presenconvert,presenconvert-benchmark}
  install -m755 collect-native-manifest.sh "$pkgdir/usr/bin/presenconvert-native-manifest"
  ln -s presenconvert "$pkgdir/usr/bin/prezi-converter"
  ln -s presenconvert-benchmark "$pkgdir/usr/bin/prezi-benchmark"
  ln -s presenconvert-native-manifest "$pkgdir/usr/bin/prezi-native-manifest"
  install -Dm644 presenconvert.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/presenconvert.svg"
  ln -s presenconvert.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/prezi-converter.svg"
  install -Dm644 packaging/presenconvert.desktop "$pkgdir/usr/share/applications/presenconvert.desktop"
  # Preserve old pinned desktop IDs, without showing a duplicate menu entry.
  sed '/^Name=/a NoDisplay=true' packaging/presenconvert.desktop > "$pkgdir/usr/share/applications/prezi-converter-pacman-test.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSE-STATUS.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE-STATUS.md"
  install -dm755 "$pkgdir/usr/share/doc/$pkgname"
  install -m644 README.md README.pt-BR.md SECURITY.md THIRD_PARTY_LICENSES.md AUTHORS.md ROADMAP.md CHANGELOG.md APPIMAGE.md docs/MIGRATION.md docs/RELEASE-GATES.md "$pkgdir/usr/share/doc/$pkgname/"
}
