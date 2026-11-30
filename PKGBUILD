# Maintainer: agony <27015 at riseup dot net>

pkgname=garage-webadmin-git
pkgver=r204.7b3fede
pkgrel=1
pkgdesc='Administer your Garage cluster in the browser (git version)'
arch=('any')
url='https://git.deuxfleurs.fr/Deuxfleurs/garage-webadmin'
license=('AGPL-3.0-only')
makedepends=('git' 'nodejs' 'npm')
provides=('garage-webadmin')
conflicts=('garage-webadmin')
source=("garage-webadmin::git+${url}.git")
sha256sums=('SKIP')

_npm_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
  export npm_config_update_notifier=false
}

pkgver() {
  cd garage-webadmin
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd garage-webadmin
  _npm_env
  npm ci --ignore-scripts --no-audit --no-fund
}

build() {
  cd garage-webadmin
  _npm_env
  npm run build
}

check() {
  cd garage-webadmin
  [[ "$(grep -o '<title>.*</title>' dist/index.html)" == '<title>Garage Web Admin</title>' ]]
  test -f "dist$(grep -o '/assets/index-[^"]*\.js' dist/index.html)"
}

package() {
  cd garage-webadmin
  install -d "${pkgdir}/usr/share/webapps/garage-webadmin"
  cp -r --no-preserve=ownership dist/. "${pkgdir}/usr/share/webapps/garage-webadmin/"
}
