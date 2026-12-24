# Maintainer: mp0rta <contact@mp0rta.dev>
pkgname=mqvpn-bin
pkgver=0.25.0
pkgrel=1
pkgdesc="Multipath VPN using MASQUE CONNECT-IP (RFC 9484) and Multipath QUIC (prebuilt binary)"
arch=(x86_64 aarch64)
url="https://github.com/mqvpn/mqvpn"
license=(Apache-2.0)
depends=(libevent gcc-libs glibc)
provides=(mqvpn)
conflicts=(mqvpn)
options=(!strip !debug)
source_x86_64=("https://github.com/mqvpn/mqvpn/releases/download/v${pkgver}/mqvpn_${pkgver}_amd64.tar.gz")
source_aarch64=("https://github.com/mqvpn/mqvpn/releases/download/v${pkgver}/mqvpn_${pkgver}_arm64.tar.gz")
sha256sums_x86_64=('ba4126af6fb4fdeacc162b3b5cb89fbcec0bfa3fb501c278c9912a4002618a58')
sha256sums_aarch64=('adfa2d5f8b688543f05378f31447047f8ee61db799401c0b157ed24ef811a1a0')

package() {
  install -Dm755 bin/mqvpn "${pkgdir}/usr/bin/mqvpn"
  install -Dm755 bin/mqvpn-server-info "${pkgdir}/usr/bin/mqvpn-server-info"
  install -Dm755 bin/mqvpnctl "${pkgdir}/usr/bin/mqvpnctl"
  install -Dm755 lib/mqvpn/mqvpn-server-nat.sh "${pkgdir}/usr/lib/mqvpn/mqvpn-server-nat.sh"
  # The NAT script runs this helper from its own directory.
  install -Dm755 lib/mqvpn/mqvpn-nat-config "${pkgdir}/usr/lib/mqvpn/mqvpn-nat-config"
  # The release tarball's units are generated for /usr/local.
  local unit
  for unit in systemd/*.service; do
    sed 's#/usr/local/#/usr/#g' "$unit" | install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/${unit##*/}"
  done
  # mqvpn-desktop.service reads this file.
  install -Dm644 share/mqvpn/desktop.conf "${pkgdir}/usr/share/mqvpn/desktop.conf"
  install -Dm644 -t "${pkgdir}/etc/mqvpn" etc/mqvpn/*.conf.example
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE NOTICE
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/third-party" third-party/*.txt
}
