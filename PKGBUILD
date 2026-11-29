# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-star-bin
pkgver=0.8.0b1
pkgrel=1
pkgdesc="TwilightMC launcher (Star beta)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-only' 'Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib')
provides=('twilightmc' 'twilightmc-bin')
conflicts=('twilightmc' 'twilightmc-bin')
options=('!strip')
source=("twilightmc-star-bin-v0.8.0b1.tar.zst::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/releases/download/v0.8.0b1/twilight-v0.8.0b1-linux-gcc-x86_64.tar.zst")
sha256sums=('8036117fef4a416dc7c88e5bcf7ed48cd0d052b9a986ec951fb811a3424c9379')

package() {
  cd "$srcdir"
  tar -xf "twilightmc-star-bin-v0.8.0b1.tar.zst"
  install -Dm755 */twilight "$pkgdir/usr/bin/twilight"
  install -Dm755 */twilight-ui "$pkgdir/usr/bin/twilight-ui"
  if [ -f */README.md ]; then install -Dm644 */README.md "$pkgdir/usr/share/doc/twilightmc-star-bin/README.md"; fi
  if [ -f */LICENSE.md ]; then install -Dm644 */LICENSE.md "$pkgdir/usr/share/licenses/twilightmc-star-bin/LICENSE.md"; fi
}
