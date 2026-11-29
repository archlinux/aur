# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-snapshot-bin
pkgver=snapshot
pkgrel=1
pkgdesc="TwilightMC launcher (snapshot)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-only' 'Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib')
provides=('twilightmc' 'twilightmc-bin')
conflicts=('twilightmc' 'twilightmc-bin')
options=('!strip')
source=("twilightmc-snapshot-bin-snapshot.tar.zst::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/releases/download/snapshot/twilight-snapshot-v0.8.0-29112026-adfc582-linux-gcc-x86_64.tar.zst")
sha256sums=('3101e6480b801fd4519d82e0d477bf77624c43d4d6442161a392d4eb6f332e9c')

package() {
  cd "$srcdir"
  tar -xf "twilightmc-snapshot-bin-snapshot.tar.zst"
  install -Dm755 */twilight "$pkgdir/usr/bin/twilight"
  install -Dm755 */twilight-ui "$pkgdir/usr/bin/twilight-ui"
  if [ -f */README.md ]; then install -Dm644 */README.md "$pkgdir/usr/share/doc/twilightmc-snapshot-bin/README.md"; fi
  if [ -f */LICENSE.md ]; then install -Dm644 */LICENSE.md "$pkgdir/usr/share/licenses/twilightmc-snapshot-bin/LICENSE.md"; fi
}
