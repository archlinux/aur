# Maintainer: Kainoa Kanter <kainoa@t1c.dev>
pkgname=blacksmith-cli-bin
pkgver=0.7.72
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
sha256sums_x86_64=('29743a649a45e0c3a3379b0ff906338547a90f7f6060ae3272a4662ee864c9f6')
sha256sums_aarch64=('9a9e8911e8a575bf5b937f29cc8de442118083309e8453f30983a009fdfeae8b')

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
