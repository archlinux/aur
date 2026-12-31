# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bloodshot-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Code-first GPU motion graphics and film studio"
arch=('x86_64')
url="https://github.com/anomalyco/bloodshot"
license=('MIT' 'LGPL-3.0-or-later')
provides=('bloodshot')
conflicts=('bloodshot')
depends=('cairo' 'fontconfig' 'freetype2' 'fribidi' 'glu' 'harfbuzz' 'libexif' 'libgcc' 'libpng' 'libxcb' 'libxkbcommon' 'wayland' 'zlib')
options=('!debug' '!strip')
source_x86_64=("bloodshot-0.1.2-linux-x64.tar.gz::https://anoma.ly/release/bloodshot/files/37a3842021b63577173ffcdda221608a6ac5f36ffa27f74e648754028fe73e2c/bloodshot-0.1.2-linux-x64.tar.gz")
sha256sums_x86_64=('37a3842021b63577173ffcdda221608a6ac5f36ffa27f74e648754028fe73e2c')

package() {
  install -Dm755 "$srcdir/bloodshot" "$pkgdir/usr/lib/bloodshot/bloodshot"
  for lib in libavcodec.so.62 libavformat.so.62 libavutil.so.60 libswresample.so.6 libswscale.so.9; do
    install -Dm755 "$srcdir/lib/$lib" "$pkgdir/usr/lib/bloodshot/lib/$lib"
  done
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/bloodshot/bloodshot "$pkgdir/usr/bin/bloodshot"
  for doc in LICENSE THIRD-PARTY-NOTICES.md FFmpeg-LICENSE.txt; do
    if [ -f "$srcdir/$doc" ]; then
      install -Dm644 "$srcdir/$doc" "$pkgdir/usr/share/licenses/$pkgname/$doc"
    fi
  done
}
