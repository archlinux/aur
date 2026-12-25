# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bloodshot-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Code-first GPU motion graphics and film studio"
arch=('x86_64')
url="https://github.com/anomalyco/bloodshot"
license=('MIT')
provides=('bloodshot')
conflicts=('bloodshot')
depends=('cairo' 'fontconfig' 'freetype2' 'fribidi' 'glu' 'harfbuzz' 'libexif' 'libgcc' 'libpng' 'libxcb' 'libxkbcommon' 'wayland' 'zlib')
options=('!debug' '!strip')
source_x86_64=(
  "bloodshot-0.1.1-linux-x64.tar.gz::https://anoma.ly/release/bloodshot/files/81e318b5fcd81b150e132d4a982801979933cabb27cb2b17d537fe5045decb1f/bloodshot-0.1.1-linux-x64.tar.gz"
  "ffmpeg-8.1.3-linux64-gpl-shared-8.1.tar.xz::https://github.com/FFmpeg-Builds/FFmpeg-Builds/releases/download/autobuild-2026-11-30-12-45/ffmpeg-n8.1.3-1018-g945159fc5b-linux64-gpl-shared-8.1.tar.xz"
)
sha256sums_x86_64=('81e318b5fcd81b150e132d4a982801979933cabb27cb2b17d537fe5045decb1f' 'e74164b65c9ea1487ace76af2c1ff7b3b1476bd4d62bd584b0fd986e0a8f3222')

package() {
  install -Dm755 "$srcdir/bloodshot" "$pkgdir/usr/lib/bloodshot/bloodshot"
  install -d "$pkgdir/usr/lib/bloodshot"
  for lib in libswscale.so.9 libavformat.so.62 libavcodec.so.62 libavutil.so.60 libswresample.so.6; do
    cp -a "$srcdir/ffmpeg-n8.1.3-1018-g945159fc5b-linux64-gpl-shared-8.1/lib/$lib"* "$pkgdir/usr/lib/bloodshot/"
  done
  chmod 755 "$pkgdir"/usr/lib/bloodshot/lib*.so*
  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/bloodshot" <<'WRAP'
#!/bin/sh
export LD_LIBRARY_PATH=/usr/lib/bloodshot${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}
exec /usr/lib/bloodshot/bloodshot "$@"
WRAP
  chmod 755 "$pkgdir/usr/bin/bloodshot"
  if [ -f "$srcdir/LICENSE" ]; then
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
  if [ -f "$srcdir/ffmpeg-n8.1.3-1018-g945159fc5b-linux64-gpl-shared-8.1/LICENSE.txt" ]; then
    install -Dm644 "$srcdir/ffmpeg-n8.1.3-1018-g945159fc5b-linux64-gpl-shared-8.1/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/FFmpeg-LICENSE.txt"
  fi
}
