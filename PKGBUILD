# Maintainer: tee < teeaur at duck dot com >
pkgname=litestream-bin
pkgver=0.5.19
pkgrel=1
pkgdesc="Streaming replication for SQLite"
arch=(x86_64)
url="https://litestream.io"
license=('Apache-2.0')
provides=('litestream')
conflicts=('litestream')
_src='https://github.com/benbjohnson/litestream'
source_x86_64=("$url/releases/download/v$pkgver/litestream-$pkgver-linux-x86_64.deb"
  "$url/raw/v$pkgver/LICENSE")
b2sums_x86_64=('7cfc4ede229695cb4702ef2f3e134ecab6d40a59ac7f5368a2dfcc25779d1b25a54f255bd5028679f666c73b4c0bd780a8aeb3626cef660728fe7aa5c4a236b6'
               '1bbdb8ea81b42a8ce554f92fd57009eef6b296472f910c5542d8a445e34bb0eee0e627a74462b9f453fe9d8853bde71fdb0eea11102bb604129753de6ecc6e06')

package() {
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  cd "$pkgdir"
  tar -xf "$srcdir"/data.tar.gz
  mv lib usr
}
