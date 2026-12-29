# Maintainer: Christoph Langner <mail@christoph-langner.de>
pkgname=histreel
pkgver=0.5.2
pkgrel=1
pkgdesc="Your terminal year, rewound: shell history wrapped as a TUI with SVG, PNG and HTML export"
arch=('any')
url="https://github.com/freiversum/histreel"
license=('GPL-3.0-or-later' 'OFL-1.1')
depends=('python' 'python-textual')
optdepends=('librsvg: PNG export'
  'resvg: PNG export (alternative)'
  'git: commit counts'
  'gitleaks: find more passwords and tokens'
  'tealdeer: tldr examples for frequent commands')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b16284f8224391e9926f8874487fe44c201ebf5276732542a5e5840850aee7a6')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  python -m pytest -q
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 histreel/data/LICENSE-*.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
