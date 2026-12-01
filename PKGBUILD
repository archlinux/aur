# Maintainer: Xavier Francisco <echo moc.liamg@ocsicnarf.n.reivax | rev>

pkgname=jev-axi
pkgver=0.7.4
pkgrel=2
pkgdesc="Agent-ergonomic CLI for TypeSafe's Jev: calibrated judgments (pick, rate, check, rank, triage, guard) from the shell"
arch=('any')
url="https://github.com/shiftynick/jev-axi"
license=('MIT')
depends=('nodejs>=22')
makedepends=('npm')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tgz::https://registry.npmjs.org/$pkgname/-/$pkgname-$pkgver.tgz")
noextract=("$pkgname-$pkgver.tgz")
sha256sums=('046f62f6305cbc56e4bda15cdb3b441f7054f4d45c0dfd730640c4f1bed87d08')

# npm runs in build(), outside fakeroot: under fakeroot, npm's worker threads and
# faked deadlock on the SysV message queue (all blocked in msgsnd, no CPU, for hours).
build() {
  npm install -g --cache "$srcdir/npm-cache" --no-audit --no-fund --no-update-notifier \
    --prefix "$srcdir/stage/usr" "$srcdir/$pkgname-$pkgver.tgz"
}

package() {
  cp -a "$srcdir/stage/usr" "$pkgdir/"

  # npm can create directories with nondeterministic permissions.
  find "$pkgdir/usr" -type d -exec chmod 755 {} +
  chown -R root:root "$pkgdir"

  install -Dm644 "$pkgdir/usr/lib/node_modules/$pkgname/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
