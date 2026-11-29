# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-bolide-bin
pkgver=alpha-v0.7.1
pkgrel=1
pkgdesc="TwilightMC launcher (Bolide alpha)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-only' 'Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib')
provides=('twilightmc' 'twilightmc-bin')
conflicts=('twilightmc' 'twilightmc-bin')
options=('!strip')
source=("twilightmc-bolide-bin-alpha-v0.7.1.tar.zst::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/releases/download/alpha-v0.7.1/twilight-alpha-v0.7.1-linux-gcc-x86_64.tar.zst")
sha256sums=('48ab0b74c24ea481188a2d36081e12ab2cb289a84e2f7f4325b68e7329eab494')

package() {
  cd "$srcdir"
  tar -xf "twilightmc-bolide-bin-alpha-v0.7.1.tar.zst"
  install -Dm755 */twilight "$pkgdir/usr/bin/twilight"
  install -Dm755 */twilight-ui "$pkgdir/usr/bin/twilight-ui"
  if [ -f */README.md ]; then install -Dm644 */README.md "$pkgdir/usr/share/doc/twilightmc-bolide-bin/README.md"; fi
  if [ -f */LICENSE.md ]; then install -Dm644 */LICENSE.md "$pkgdir/usr/share/licenses/twilightmc-bolide-bin/LICENSE.md"; fi
}
