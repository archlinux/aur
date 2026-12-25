pkgname=trackr-server
pkgver=0.3.0
pkgrel=1
pkgdesc='Server for trackr: collects, ranks and translates Linux and open source news'
arch=('x86_64' 'aarch64')
url='https://github.com/kristyancarvalho/trackr'
license=('GPL-3.0-only')
depends=('python>=3.14' 'python<3.15')
makedepends=('python-pip')
conflicts=('trackr<0.2.0')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e3a8ca06fa412844c4150a63fa710b6519729e81487341d7a41e33b25bfca84e')

build() {
  cd "trackr-$pkgver/backend"
  python -m pip install --target "$srcdir/lib" --require-hashes --no-deps --no-compile --no-cache-dir --disable-pip-version-check --requirement requirements.lock
}

package() {
  cd "trackr-$pkgver"
  local root="$pkgdir/usr/lib/trackr-server"
  local share="$pkgdir/usr/share/trackr-server"
  install -d "$root"
  cp -R --no-preserve=ownership "$srcdir/lib" backend/src "$root/"
  install -Dm644 backend/alembic.ini -t "$root"
  python -m compileall -q -s "$pkgdir" "$root"
  install -Dm644 config/default-sources.toml config/trackr.example.toml -t "$share"
  install -Dm755 packaging/aur/trackr-server/trackr-server "$pkgdir/usr/bin/trackr-server"
  install -Dm644 packaging/aur/trackr-server/trackr-server.service -t "$pkgdir/usr/lib/systemd/user"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
