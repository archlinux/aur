# Maintainer: Agil Mammadov <mammadovagil@proton.me>

pkgname=neonctl
pkgver=9.15.0
pkgrel=1
pkgdesc='Neon CLI: manage Neon serverless Postgres from the terminal (provides neon and neonctl)'
arch=('x86_64' 'aarch64')
url='https://github.com/neondatabase/neon-pkgs'
license=('Apache-2.0')
depends=('nodejs>=20.19')
makedepends=('npm')
optdepends=('postgresql: native psql client for the --psql flag (an embedded fallback is used otherwise)'
            'libsecret: system keyring access for stored credentials')
noextract=("$pkgname-$pkgver.tgz")
source=("https://registry.npmjs.org/$pkgname/-/$pkgname-$pkgver.tgz")
sha256sums=('1d30707466cfa8c3b7a0de7d0dd17203a3c485cf0b43ab851dea1eefd8bfcc95')

package() {
  npm install -g \
    --prefix "$pkgdir/usr" \
    --cache "$srcdir/npm-cache" \
    --no-audit --no-fund --no-update-notifier \
    "$srcdir/$pkgname-$pkgver.tgz"

  rm -rf "$pkgdir/usr/etc" "$srcdir/npm-cache"
  find "$pkgdir" -name package.json -print0 | xargs -0 -r sed -i "s|$pkgdir||g;s|$srcdir||g"

  chown -R root:root "$pkgdir"
  find "$pkgdir/usr" -type d -exec chmod 755 {} +

  install -d "$pkgdir/usr/share/bash-completion/completions"
  HOME="$srcdir" "$pkgdir/usr/bin/neon" completion \
    > "$pkgdir/usr/share/bash-completion/completions/neon"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "../../../lib/node_modules/$pkgname/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
