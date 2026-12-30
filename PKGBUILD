## Maintainer: AudioLinux  <audiolinux AT fastmail DOT fm>

pkgname=hqplayer-network-audio-daemon
_debpkgver=6.2.0-73
pkgver=6.2.0
pkgrel=3
pkgdesc="Signalyst Network Audio Daemon"
arch=('x86_64' 'aarch64')
url="http://www.signalyst.com/consumer.html"
license=('custom')
depends=('alsa-lib' 'libgcc' 'libstdc++' 'glibc')
source=('networkaudio.service')
source_aarch64=("https://www.signalyst.com/bins/naa/linux/trixie/networkaudiod_"$_debpkgver"_arm64.deb")
source_x86_64=("https://www.signalyst.com/bins/naa/linux/trixie/networkaudiod_"$_debpkgver"_amd64.deb")
sha256sums=('75d45b226dcbb78dfb61e941ee5ef2a8f0d88efbf414d2618b42520fe3cb129e')
sha256sums_x86_64=('43e7d865c4579355eac190bbc29ca59b7cef1f07a9004a2f4a88ad2d66005cc0')
sha256sums_aarch64=('f7f9285bcbc417a99379922f569506827bab8622768f25bee11d3de0484ae39e')

package() {
 bsdtar xf data.tar.xz -C "$srcdir"

  install -Dm644 "$srcdir/etc/default/networkaudiod" "$pkgdir/etc/default/networkaudiod"
  install -Dm644 "$srcdir/etc/networkaudiod/networkaudiod.xml" "$pkgdir/etc/networkaudiod/networkaudiod.xml"
  install -Dm644 "$srcdir/usr/lib/systemd/system/networkaudiod.service" "$pkgdir/usr/lib/systemd/system/networkaudio.service"
  install -Dm644 "$srcdir/networkaudio.service" "$pkgdir/usr/lib/systemd/user/networkaudio.service"
  install -Dm644 "$srcdir/usr/share/doc/networkaudiod/copyright" "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  install -Dm755 "$srcdir/usr/sbin/networkaudiod" "$pkgdir/usr/bin/networkaudiod"
}

