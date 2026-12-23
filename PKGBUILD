# Maintainer: Nebulosa  <nebulosa2007-at-yandex-dot-ru>

pkgname=3x-ui-bin
pkgver=3.13.0
pkgrel=1
pkgdesc="Xray panel supporting multi-protocol multi-user expire day & traffic & IP limit"
arch=(aarch64 armv7h i686 x86_64)
url="https://github.com/MHSanaei/${pkgname%-bin}"
license=(GPL-3.0-only)
depends=(sh)
optdepends=(
  'acme.sh: Certificate Management'
  'fail2ban: IP Limit Management'
  'openldap: LDAP integration'
  'openssh: SSH Port Forwarding Management'
  'postgresql: recommended for high client counts or multi-node setups'
  'speedtest-cli: Speedtest by Ookla'
  'ufw: Firewall Management'
)
provides=(${pkgname%-bin})
conflicts=(${pkgname%-bin})
options=(!debug)
source_aarch64=($url/releases/download/v$pkgver/${pkgname:1:4}-linux-arm64.tar.gz)
source_armv7h=( $url/releases/download/v$pkgver/${pkgname:1:4}-linux-armv7.tar.gz)
source_i686=(   $url/releases/download/v$pkgver/${pkgname:1:4}-linux-386.tar.gz)
source_x86_64=( $url/releases/download/v$pkgver/${pkgname:1:4}-linux-amd64.tar.gz)
sha256sums_aarch64=('0ac5479484ec6256319cf88ffa5e640d941ee243075a4725e465fd17d805d701')
sha256sums_armv7h=('b4280bdfd85c6e4ce77d30c8479b0e8a606421362a13bcbc30b309558e53009c')
sha256sums_i686=('9091c90766008644cb3d7e8cb1d988a96a2436e1cb90ca5e0b5738f8af8e1537')
sha256sums_x86_64=('7aa3b6126dc28e72605965e239cdb18fff87d065f555ac634694713b74ce3086')
b2sums_aarch64=('1017f9229133b1c8d794f06562efb8e2beae6d35ab78877dbf217a2b6050f02717f0d0458c85ede85d3c2fc2e0af55becaa028754680da25ab8c74e061453d31')
b2sums_armv7h=('4a2f6e8348c2b2e996f3246f11272d78ad48e5820c17d599c5ee7d35e174bc6e3865e8e27d87ad13e569c03cc7f3bba023260778719efab729a7b6b1bde3167e')
b2sums_i686=('8a1264ecc686af0b4cdc401b0ab8b216e1bbfde1e9169b3bf595977cdbaf5bb11f717d9c28ff1b280413875d059a188fe09eaffbbe9aaf862cfffa9ced697135')
b2sums_x86_64=('9197ce178fe6a7c0f45bbc49bcfd09c7fb6faa91853fe38ab3e6b9106c50d4ae162a2bfd514d63001bb2f5d5b80029772f9acfcf1c89b8f7cb501a5380020147')

prepare() {
  cd ${pkgname:1:4}
  sed -i 's|:=/usr/local|:=/usr/lib|;s|:=/etc|:=/usr/lib|'                                   ${pkgname:1:4}.sh
  sed -i 's|&& legacy_version\( 0\)\?|\&\& echo "Please use AUR helper for this function"|g' ${pkgname:1:4}.sh
  sed -i 's|&& uninstall\( 0\)\?|\&\& echo "Please use AUR helper for this function"|g'      ${pkgname:1:4}.sh
  sed -i 's|&& update_menu|\&\& echo "Please use AUR helper for this function"|'             ${pkgname:1:4}.sh
  sed -i 's|&& update 0$|\&\& echo "Please use AUR helper for this function"|'               ${pkgname:1:4}.sh
  sed -i 's|&& update$|\&\& echo "Please use AUR helper for this function"|'                 ${pkgname:1:4}.sh
  sed -i 's|=/usr/local|=/usr/lib|'                                                          ${pkgname:1:4}.service.arch
  sed -i '/^ReadWritePaths=/s|$| -/usr/lib/x-ui|'                                            ${pkgname:1:4}.service.arch
}

package() {
  cd ${pkgname:1:4}
  install -vDm 755 ${pkgname:1:4}.sh                 "$pkgdir"/usr/bin/${pkgname:1:4}
  install -vDm 755 ${pkgname:1:4}                 -t "$pkgdir"/usr/lib/${pkgname:1:4}/
  install -vDm 755 bin/xray-linux-*               -t "$pkgdir"/usr/lib/${pkgname:1:4}/bin/
  install -vDm 755 bin/mtg-linux-*                -t "$pkgdir"/usr/lib/${pkgname:1:4}/bin/
  install -vDm 644 bin/geo{ip,site}.dat           -t "$pkgdir"/usr/lib/${pkgname:1:4}/bin/
  install -vDm 644 ${pkgname:1:4}.service.arch       "$pkgdir"/usr/lib/systemd/system/${pkgname:1:4}.service
}
