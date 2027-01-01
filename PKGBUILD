# Maintainer: André Herbst <moormaster@gmx.net>
# Contributor: Carl Smedstad <carl.smedstad at protonmail dot com>
# Contributor: Hojjat Ali Mohammadi <safeith@gmail.com>

pkgname=cyberghostvpn
pkgver=1.6.0
pkgrel=2
pkgdesc="CyberGhost VPN"
url="https://www.cyberghostvpn.com"
arch=('x86_64')
license=(custom:cyberghostvpn)
depends=(
  bash
  curl
  openvpn
  wireguard-tools
  resolvconf
)
makedepends=(
  ca-certificates
  openssl
  zip
)

_variant="linux-x86_64"
_archive="${pkgname}-${_variant}-${pkgver}"

source=("${_archive}.zip::https://www.cyberghostvpn.com/download-linux"
        "http://crt.sectigo.com/SectigoRSAOrganizationValidationSecureServerCA.crt")
sha256sums=('5e7f69f9714c748a094339fc2f1e75ebcf6ed13a2ad857d29dbc50577a24b30a'
            '72a34ac2b424aed3f6b0b04755b88cc027dccc806fddb22b4cd7c47773973ec0')

package() {
  _installdir=usr/local/cyberghost

  cd "$_archive"

  install -Dm 755 cyberghost/cyberghostvpn "$pkgdir/${_installdir}/cyberghostvpn"
  install -Dm 755 cyberghost/update-systemd-resolved "$pkgdir/${_installdir}/update-systemd-resolved"

  install -Dm 644 cyberghost/openvpn/ca.crt "$pkgdir/${_installdir}/openvpn/ca.crt"
  install -Dm 644 cyberghost/wireguard/ca.crt "$pkgdir/${_installdir}/wireguard/ca.crt"

  install -dm 755 $pkgdir/usr/bin
  ln -s /${_installdir}/cyberghostvpn $pkgdir/usr/bin/cyberghostvpn
  ln -s /${_installdir}/update-systemd-resolved $pkgdir/usr/bin/update-systemd-resolved
}
