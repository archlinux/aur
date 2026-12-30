# Maintainer: Nebulosa  <nebulosa2007-at-yandex-dot-ru>

pkgname=3x-ui-bin
pkgver=3.13.5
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
sha256sums_aarch64=('cfee1e8ee0c6bae670e668fdf67145d85abb127bacac2217124eebc111335189')
sha256sums_armv7h=('a3f55a376bc474491468466f1cb0da358eef3cc15e700ee9d5d6c71cbb76a87a')
sha256sums_i686=('3d754410b8b449e9cbd3cb2e97fedc9350d14069e5e9911b5de85d82574724e1')
sha256sums_x86_64=('580cb7efc0e9924b4178216aad043a491cc3fd6ca9020ce2f8db38f1ee883543')
b2sums_aarch64=('9adc1c069ad1cf3bd47678356f5941fc9b989a35274e2518a79a81eaebc6f87bc507ec50bc31c7009200675d77c2e856ed4e2739474cc3305dee7e739409d4fe')
b2sums_armv7h=('d9d0133acb4b6e2afce45385c2fe9a6be458df767d30bb2d4f79b14f7bcb2b0234e3be26281f01ce86a5868dfe06612bfc2852584b52e9081ee375d9c0f92dbe')
b2sums_i686=('3271adbd2d7168bf854af8ecb3eff257f7158c8e0391fb0918c53988fef1b667f28f0fd486dea9d2b97c28ba413a9b142637106ff734907016b7612d32b6137c')
b2sums_x86_64=('339c76681b51ed5685ef7a862e91be56ee929020c7cdd6a6413c3bd9aa951804337179506cb5b3584946d2178603cc22215f6c7ab14ac5638dab10ec45d20619')

prepare() {
  cd ${pkgname:1:4}

 sed -i -E \
  -e 's#:=/usr/local#:=/usr/lib#' \
  -e 's#:=/etc#:=/usr/lib#' \
  -e 's#&& (legacy_version|uninstall|update_menu|update|install_panel|update_dev)( 0)?[[:blank:]]*$#\&\& echo "Please use AUR helper for this function"#' \
  ${pkgname:1:4}.sh

 sed -i -E \
  -e 's#=/usr/local#=/usr/lib#' \
  -e '/^ReadWritePaths=/s#$# -/usr/lib/x-ui#' \
  ${pkgname:1:4}.service.arch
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
