# Maintainer: XSilverTH <XSilverTH@proton.me>
pkgname=eliteping-bin
pkgver=1.6.0
pkgrel=1
pkgdesc='ElitePing Linux desktop client and connection core'
arch=('x86_64')
url='https://eliteping.ir/download'
license=('LicenseRef-Proprietary')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'gtk3'
  'libdrm'
  'libcups'
  'libxcb'
  'libxdamage'
  'libxfixes'
  'libxkbcommon'
  'libxss'
  'libxtst'
  'mesa'
  'nspr'
  'nss'
  'openvpn'
  'iproute2'
  'iputils'
  'nftables'
  'polkit'
  'systemd'
  'wireguard-tools'
)
makedepends=('binutils' 'libarchive')
optdepends=('xdg-utils: desktop integration helpers')
provides=('eliteping')
conflicts=('eliteping')
install=eliteping-bin.install
source=("https://eliteping.net/updates/next/ElitePing-${pkgver}-amd64.deb")
sha256sums=('98caa69ee7ba6de774cd7ebc5206ed9e8b2da5c0417a5e301d1fb005d991e787')

package() {
  local deb="${srcdir}/ElitePing-${pkgver}-amd64.deb"

  # The upstream Debian archive contains the same app payload; extract its
  # data archive without running Debian maintainer scripts.
  ar p "$deb" data.tar.gz | bsdtar -xf - -C "$pkgdir"

  install -Dm644 "$pkgdir/opt/ElitePing/eliteping-core.service" \
    "$pkgdir/usr/lib/systemd/system/eliteping-core.service"
  install -Dm644 "$pkgdir/opt/ElitePing/eliteping-core.socket" \
    "$pkgdir/usr/lib/systemd/system/eliteping-core.socket"
  install -Dm644 /dev/null "$pkgdir/usr/lib/sysusers.d/eliteping.conf"
  printf 'g eliteping - - -\n' > "$pkgdir/usr/lib/sysusers.d/eliteping.conf"

  rm "$pkgdir/opt/ElitePing/eliteping-core.service" \
    "$pkgdir/opt/ElitePing/eliteping-core.socket"
  # Upstream's postinst sets this helper setuid so Electron's sandbox works.
  chmod 4755 "$pkgdir/opt/ElitePing/chrome-sandbox"

  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LicenseRef-Proprietary" <<'EOF'
ElitePing is proprietary software distributed by ElitePing.
All rights reserved.

Refer to the vendor's current terms at:
https://eliteping.ir/terms-of-service

This notice does not grant additional rights to the software.
EOF
}
