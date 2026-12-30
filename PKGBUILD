# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# Moss Roots: open-source, ToS-safe, stdlib-only multi-agent coordinator,
# sandboxed agent harness, QR mobile pairing, and remote host standby/wake
# daemon for the MOSS ecosystem.

pkgname=moss-roots
pkgver=0.1.0
pkgrel=1
pkgdesc="Open-source, ToS-safe, stdlib-only multi-agent coordinator and remote wake daemon for the MOSS ecosystem."
arch=('any')
url="https://gitlab.com/Bingusfan360/moss-roots"
license=('AGPL-3.0-or-later')
depends=('python>=3.12')
optdepends=(
  'moss: MahoragaOS node daemon'
  'moss-language: MOSS compiler for moss_check tool'
  'moss-ai: local moss-v5-server AI backend'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$url/-/archive/v${pkgver}/moss-roots-v${pkgver}.tar.gz")
sha256sums=('627af5c956c03e4368739e0da7875e39dec335a60c710509da180fa8c2a46e69')

build() {
  cd "moss-roots-v${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "moss-roots-v${pkgver}"
  python -m unittest discover -s tests
}

package() {
  cd "moss-roots-v${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 packaging/aur/moss-roots.service "$pkgdir/usr/lib/systemd/user/moss-roots.service"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
