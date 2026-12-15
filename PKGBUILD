# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=wifiman-desktop
pkgver=1.3.3
pkgrel=1
pkgdesc="Network analysis and WiFi speed testing tool by Ubiquiti"
arch=('x86_64')
url="https://ui.com"
license=('LicenseRef-unknown')
depends=(
  'bash'
  'gtk3'
  'iw'
  'libayatana-appindicator'
  'libsoup3'
  'net-tools'
  'networkmanager'
  'webkit2gtk-4.1'
  'wireless_tools'
  'systemd'
)
makedepends=('desktop-file-utils')
optdepends=(
  'resolvconf: for DNS functionality'
  'sudo: elevate privileges'
)
install="$pkgname.install"
source=("https://desktop.wifiman.com/$pkgname-$pkgver-amd64.deb")
sha256sums=('a17ee010d18b59979ebb61c05a67e07581fba905e1a35046e6c2bfc616695b88')

package() {
  bsdtar -xvf data.tar.gz -C "$pkgdir/"

  desktop-file-edit --set-key=Name --set-value="Wifiman Desktop" \
    "$pkgdir/usr/share/applications/$pkgname.desktop"

  install -d "$pkgdir/usr/lib/systemd/system"
  mv "$pkgdir/usr/lib/$pkgname/$pkgname.service" "$pkgdir/usr/lib/systemd/system/"
}
