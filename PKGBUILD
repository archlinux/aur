# Maintainer: LA-MJ <4mr.minj [at] goooglemail>
# Contirbutor: Everything2067 <anand shaurya at proton dot me>
# Contributor: Brian Wo <brianwo at protonmail dot com>
# Contributor: Matt Quintanilla <matt @ matt quintanilla . xyz>
# Contributor: Chih-Hsuan Yen <yan12125@archlinux.org>

pkgname=web-ext
# https://github.com/mozilla/web-ext/releases
pkgver=10.10.0
pkgrel=2
pkgdesc='A command line tool to help build, run, and test web extensions'
arch=(any)
url='https://developer.mozilla.org/en-US/Add-ons/WebExtensions'
# https://github.com/mozilla/web-ext/blob/10.10.0/package.json#L118
license=('MPL-2.0')
# Per https://extensionworkshop.com/documentation/develop/getting-started-with-web-ext/, web-ext requires the current LTS (long-term support) versions of NodeJS.
# But both build and check of v10 succeeded on all (as of Dec, 2026) supported LTS versions: 22-jod, 24-krypton, and 26-lithium.
# See "engines" in https://github.com/mozilla/web-ext/blob/master/package.json
depends=('nodejs')
makedepends=('npm' 'node-gyp')
replaces=('nodejs-web-ext')
provides=('nodejs-web-ext')
conflicts=('nodejs-web-ext')
options=()
# tarball on npmjs lacks scripts for building from sources
source=("$pkgname-$pkgver.tar.gz::https://github.com/mozilla/web-ext/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('bf598d2a7f9a03a92da1587eb85e9e79af55896451ebadc40a75aa65cd9da7ff')

prepare() {
  cd "$srcdir"

  # -build for running webpack and tests, and the original for actual packaging
  cp -a $pkgname-$pkgver{,-build}
}

build() {
  cd "$srcdir/$pkgname-$pkgver-build"

  # Mozilla recommends running npm ci instead of npm install.
  # Thanks to Manuel Reimer for suggesting this.
  npm ci
  # npm audit fix --force --audit-level=moderate # currently 'fix --force' fails by going from 7mod to 3crit/20+hi/10+mod
  NODE_ENV=production npm run build
  cp -a lib "$srcdir/$pkgname-$pkgver"

  cd "$srcdir/$pkgname-$pkgver"
  npm ci --omit=dev
  # npm audit fix --omit=dev --force --audit-level=moderate
}

check() {
  cd "$srcdir/$pkgname-$pkgver-build"
  npm test
}

package() {
  local _npmdir="$pkgdir/usr/lib/node_modules/"

  install -Ddm755 "$_npmdir"
  cp -a --no-preserve=ownership $pkgname-$pkgver "$_npmdir/$pkgname"

  install -Ddm755 "$pkgdir/usr/bin"
  ln -s "/usr/lib/node_modules/$pkgname/bin/$pkgname.js" "$pkgdir/usr/bin/$pkgname"
}
