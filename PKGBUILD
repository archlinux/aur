# Maintainer: Lucas Silva <lcdss@live.com>

pkgname=gnosis-vpn-bin
_pkgname=gnosisvpn
pkgver=1.4.1
pkgrel=1
pkgdesc='Decentralized, trustless VPN over the HOPR mixnet (client service, CLI and tray app)'
arch=('x86_64' 'aarch64')
url='https://vpn.gnosis.eth.limo/'
license=('GPL-3.0-or-later' 'LGPL-3.0-only' 'CC-BY-SA-4.0' 'MIT')
depends=(
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'libayatana-appindicator'
  'libsoup3'
  'logrotate'
  'systemd'
  'webkit2gtk-4.1'
)
optdepends=(
  'systemd-resolved: route DNS through the tunnel via the resolved stub'
  'openresolv: route DNS through the tunnel via resolvconf'
)
provides=('gnosis-vpn' 'gnosisvpn')
conflicts=('gnosis-vpn' 'gnosisvpn')
backup=(
  'etc/gnosisvpn/config-piz-palu-dev.toml'
  'etc/gnosisvpn/config-piz-palu-prod.toml'
  'etc/gnosisvpn/config-piz-palu-staging.toml'
  'etc/gnosisvpn/gnosisvpn.env'
  'etc/logrotate.d/gnosisvpn'
  'etc/sysctl.d/99-gnosisvpn-bbr.conf'
)
options=('!strip' '!debug')
install=gnosis-vpn.install
_release="https://github.com/gnosis/gnosis_vpn/releases/download/v${pkgver}"
source_x86_64=("${_release}/${_pkgname}_${pkgver}_amd64.deb"{,.asc})
source_aarch64=("${_release}/${_pkgname}_${pkgver}_arm64.deb"{,.asc})
sha256sums_x86_64=('0a59b9792d583a6ea5797b76f5c227a774be863753827c647536a0bb050fc405'
                   'SKIP')
sha256sums_aarch64=('a49d82cb9b96ee8210c7f339739fa24bb024d29643850c440cc73e9748fe2149'
                    'SKIP')
validpgpkeys=('9A308031FD3BFE8EDBF5076D84F73FEA46D10972') # GnosisVPN <tech@hoprnet.org>

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"

  install -dm755 "$pkgdir/var/lib/gnosisvpn"

  mv "$pkgdir/usr/share/zsh/vendor-completions" "$pkgdir/usr/share/zsh/site-functions"

  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  install -dm755 "$licenses"
  mv "$pkgdir/usr/share/doc/gnosisvpn/copyright" "$licenses/copyright"
  install -m644 "$pkgdir/usr/share/gnosisvpn/curvy-zk/LICENSE" "$licenses/curvy-zk-LICENSE"
  install -m644 "$pkgdir/usr/share/gnosisvpn/geoip.NOTICE" "$licenses/geoip.NOTICE"

  rm -r "$pkgdir/usr/share/lintian"
  rm "$pkgdir/usr/share/gnosisvpn/gnosisvpn-archive-keyring.gpg"
}
