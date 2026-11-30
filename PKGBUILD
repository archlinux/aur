# Maintainer: agony <27015 at riseup dot net>

pkgname=garage-webadmin
pkgver=0.2.3
pkgrel=1
pkgdesc='Administer your Garage cluster in the browser'
arch=('any')
url='https://git.deuxfleurs.fr/Deuxfleurs/garage-webadmin'
license=('AGPL-3.0-only')
makedepends=('nodejs' 'npm')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('0cb41da740dc889a4e3daf1ce59258d7ea6fb9daab0e035581744d67b3a17efc')

_npm_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
  export npm_config_update_notifier=false
}

prepare() {
  cd "${pkgname}"
  _npm_env
  npm ci --ignore-scripts --no-audit --no-fund
}

build() {
  cd "${pkgname}"
  _npm_env
  npm run build
}

check() {
  cd "${pkgname}"
  [[ "$(grep -o '<title>.*</title>' dist/index.html)" == '<title>Garage Web Admin</title>' ]]
  test -f "dist$(grep -o '/assets/index-[^"]*\.js' dist/index.html)"
  grep -q "\`${pkgver}\`" dist/assets/login-*.js
}

package() {
  cd "${pkgname}"
  install -d "${pkgdir}/usr/share/webapps/${pkgname}"
  cp -r --no-preserve=ownership dist/. "${pkgdir}/usr/share/webapps/${pkgname}/"
}
