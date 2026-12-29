#!/bin/bash
# makepkg reads these variables and sets pkgdir itself
# shellcheck disable=SC2034,SC2154
# Maintainer: Aidan Timson (Timmo) <aidan@timmo.dev>
# The prebuilt package, from a release's kestrel-nvr archive. The release
# workflow fills in pkgver and the checksums. Only released versions are
# packaged, so the server and every client match.
pkgname=kestrel-nvr-bin
pkgver=0.7.75
pkgrel=1
pkgdesc="Your cameras, recordings and events in one place, with a server for every device (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/timmo001/kestrel"
license=('Apache-2.0' 'MIT')
depends=('glibc' 'gcc-libs')
optdepends=('ffmpeg: recording cameras')
provides=('kestrel-nvr')
# The AUR's kestrel, a file encryption tool, has a kestrel command too
conflicts=('kestrel' 'kestrel-nvr')
options=('!strip' '!debug')
install=kestrel-nvr.install
source=('kestrel-nvr.user.service' 'kestrel-nvr.system.service' 'kestrel-nvr.sysusers')
source_x86_64=("kestrel-nvr-${pkgver}-linux-x86_64.tar.gz::$url/releases/download/${pkgver}/kestrel-nvr-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("kestrel-nvr-${pkgver}-linux-aarch64.tar.gz::$url/releases/download/${pkgver}/kestrel-nvr-${pkgver}-linux-aarch64.tar.gz")
sha256sums=('SKIP' 'SKIP' 'SKIP')
sha256sums_x86_64=('34f8704ecf868e22d6a10e690eb2954a80fb917ea7332b6a18ba70f16a76645b')
sha256sums_aarch64=('1c35b98e653f453eaeb8c8f21773742b51554c0017e3567dec22564545b8eef8')

package() {
  local bundle="kestrel-nvr-${pkgver}-linux-${CARCH}/lib/kestrel-nvr"

  install -d "$pkgdir/opt" "$pkgdir/usr/bin"
  cp -a "$bundle" "$pkgdir/opt/kestrel-nvr"
  ln -s /opt/kestrel-nvr/Resources/app/kestrel "$pkgdir/usr/bin/kestrel"

  install -Dm644 kestrel-nvr.user.service "$pkgdir/usr/lib/systemd/user/kestrel-nvr.service"
  install -Dm644 kestrel-nvr.system.service "$pkgdir/usr/lib/systemd/system/kestrel-nvr.service"
  install -Dm644 kestrel-nvr.sysusers "$pkgdir/usr/lib/sysusers.d/kestrel-nvr.conf"
  install -Dm644 "$bundle/Resources/app/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$bundle/Resources/app/go2rtc/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/go2rtc.LICENSE"
  install -Dm644 "$bundle/Resources/app/yt-dlp/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/yt-dlp.LICENSE"
  install -Dm644 "$bundle/Resources/app/yt-dlp/THIRD_PARTY_LICENSES" "$pkgdir/usr/share/licenses/$pkgname/yt-dlp.THIRD_PARTY_LICENSES"
  install -Dm644 "$bundle/Resources/app/node/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/node.LICENSE"
}
