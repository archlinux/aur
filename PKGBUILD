# Maintainer: Xavier Francisco <echo moc.liamg@ocsicnarf.n.reivax | rev>

pkgname=pixelmatch
pkgver=8.0.0
pkgrel=3
pkgdesc="The smallest and fastest pixel-level image comparison library"
arch=('any')
url="https://github.com/mapbox/pixelmatch"
license=('ISC')
depends=('nodejs')
makedepends=('npm')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tgz::https://registry.npmjs.org/$pkgname/-/$pkgname-$pkgver.tgz"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/mapbox/pixelmatch/v$pkgver/LICENSE")
noextract=("$pkgname-$pkgver.tgz")
sha1sums=('e1aeaa0b6e52b87603e0a6e8ae35687e1550a143'
          'd2a857dabbb49f6c578788cbe6f44940eb2f540b')

# npm runs in build(), outside fakeroot: under fakeroot, npm's worker threads and
# faked deadlock on the SysV message queue (all blocked in msgsnd, no CPU, for hours).
build() {
  npm install -g --cache "$srcdir/npm-cache" --no-audit --no-fund --no-update-notifier \
    --prefix "$srcdir/stage/usr" "$srcdir/$pkgname-$pkgver.tgz"
}

package() {
  cp -a "$srcdir/stage/usr" "$pkgdir/"

  # Non-deterministic race in npm gives 777 permissions to random directories.
  # See https://github.com/npm/npm/issues/9359 for details.
  find "$pkgdir/usr" -type d -exec chmod 755 {} +

  # npm gives ownership of ALL FILES to build user
  # https://bugs.archlinux.org/task/63396
  chown -R root:root "$pkgdir"

  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
