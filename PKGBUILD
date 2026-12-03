# Maintainer: Kainoa Kanter <kainoa@t1c.dev>
pkgname=blacksmith-cli-bin
pkgver=0.7.68
pkgrel=1
pkgdesc='Blacksmith CLI for running and debugging GitHub Actions jobs in Testbox'
arch=('x86_64' 'aarch64')
url='https://www.blacksmith.sh/'
license=('LicenseRef-Proprietary')
depends=('sh' 'rsync' 'ca-certificates')
optdepends=('github-cli: enhanced Testbox status reporting')
provides=("blacksmith=${pkgver}")
conflicts=('blacksmith')
options=('!strip' '!debug')

_releases="https://clireleases.blacksmith.sh/cli/v${pkgver}/linux"
source_x86_64=("blacksmith-${pkgver}-x86_64::${_releases}/amd64/blacksmith")
source_aarch64=("blacksmith-${pkgver}-aarch64::${_releases}/arm64/blacksmith")
sha256sums_x86_64=('dccf83825e64a2ae0aea39e144c9c9b0a8b87830212e37256dbaabbc64291555')
sha256sums_aarch64=('43c1c2e172f9ab3eb58911977e0462585555ae989de4e7e0b2122c8cab7e1a6e')

package() {
  install -Dm755 "${srcdir}/blacksmith-${pkgver}-${CARCH}" \
    "${pkgdir}/usr/lib/blacksmith/blacksmith"

  install -dm755 "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/blacksmith" <<'WRAPPER'
#!/bin/sh
export BLACKSMITH_DISABLE_AUTO_UPDATE=1
exec /usr/lib/blacksmith/blacksmith "$@"
WRAPPER
  chmod 755 "${pkgdir}/usr/bin/blacksmith"
}
