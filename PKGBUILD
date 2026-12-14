# Maintainer: tee < teeaur at duck dot com >
pkgname=litestream-bin
pkgver=0.5.20
pkgrel=1
pkgdesc="Streaming replication for SQLite"
arch=(x86_64)
url="https://litestream.io"
license=('Apache-2.0')
provides=('litestream')
conflicts=('litestream')
_src='https://github.com/benbjohnson/litestream'
source_x86_64=("$_src/releases/download/v$pkgver/litestream-$pkgver-linux-x86_64.deb"
  "$_src/raw/v$pkgver/LICENSE")
b2sums_x86_64=('5a4191c95379caf36c6c54bac7ff919d47ced458967318dd5f349d6ad207f4d56752aab19db4f28fc80f644b635557dc0374bad5fc16416fcfef9b66eff9512e'
               '1bbdb8ea81b42a8ce554f92fd57009eef6b296472f910c5542d8a445e34bb0eee0e627a74462b9f453fe9d8853bde71fdb0eea11102bb604129753de6ecc6e06')

package() {
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  cd "$pkgdir"
  tar -xf "$srcdir"/data.tar.gz
  mv lib usr
}
