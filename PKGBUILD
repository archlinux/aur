pkgname=trackr-server
pkgver=0.2.0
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
sha256sums=('cd2a759713a46d98e17441a6ab2bf8cd823f71a5c27979dc28667095a6a099f8')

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
