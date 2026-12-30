# Maintainer: Nebulosa  <nebulosa2007-at-yandex-dot-ru>

pkgname=3x-ui
pkgver=3.13.5
pkgrel=1
pkgdesc="Xray panel supporting multi-protocol multi-user expire day & traffic & IP limit"
arch=(aarch64 armv7h i686 x86_64)
url="https://github.com/MHSanaei/$pkgname"
license=(GPL-3.0-only)
depends=(
  glibc
  sh
  x-ui-xray-core
)
makedepends=(
  go
  npm
)
optdepends=(
  '3x-ui-mtg-multi-core: MTproto support'
  'acme.sh: Certificate Management'
  'fail2ban: IP Limit Management'
  'postgresql: recommended for high client counts or multi-node setups'
  'openldap: LDAP integration'
  'openssh: SSH Port Forwarding Management'
  'speedtest-cli: Speedtest by Ookla'
  'ufw: Firewall Management'
)
options=(!debug)
source=($url/archive/v$pkgver/$pkgname-$pkgver.tar.gz)
b2sums=('b4e7f4095d53be376db35357fff6801cfcbb77a9d897a0e2b6246883f9bdf4a0f7f7d58405b89117a3fb5f6bff1cb139f8b590290fb76577f5cc9adc7337fd66')

prepare() {
  cd $pkgname-$pkgver

  sed -i -E \
   -e 's#:=/usr/local#:=/usr/lib#' \
   -e 's#:=/etc#:=/usr/lib#' \
   -e 's#&& (legacy_version|uninstall|update_menu|update|install_panel|update_dev)( 0)?[[:blank:]]*$#\&\& echo "Please use AUR helper for this function"#' \
  ${pkgname:1:4}.sh

  sed -i -E \
   -e 's#=/usr/local#=/usr/lib#' \
   -e '/^ReadWritePaths=/s#$# -/usr/lib/x-ui#' \
  ${pkgname:1:4}.service.arch

  cd frontend
  HUSKY=0 npm ci --no-fund
  npm run build
}

build() {
  cd $pkgname-$pkgver
  export TMPDIR="$srcdir"
  export CGO_CPPFLAGS=$CPPFLAGS
  export CGO_CFLAGS="$CFLAGS -D_LARGEFILE64_SOURCE"
  export CGO_CXXFLAGS=$CXXFLAGS
  export CGO_LDFLAGS=$LDFLAGS
  export CGO_ENABLED=1
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o build/$pkgname .
}

package() {
  cd $pkgname-$pkgver
  install -vDm 755 ${pkgname:1}.sh           "$pkgdir"/usr/bin/${pkgname:1}
  install -vDm 755 build/$pkgname            "$pkgdir"/usr/lib/${pkgname:1}/${pkgname:1}
  install -vDm 644 ${pkgname:1}.service.arch "$pkgdir"/usr/lib/systemd/system/${pkgname:1}.service
}
