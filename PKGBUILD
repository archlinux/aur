# Maintainer: Mark Wells <contact at markwells dot dev>
# Contributor: David Runge <dvzrv at archlinux dot org>
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=python-click-repl
pkgver=0.4.1
pkgrel=1
pkgdesc="Subcommand REPL for click apps"
arch=('any')
url="https://github.com/click-contrib/click-repl"
license=('MIT')
depends=(
    'python'
    'python-click>=7.0'
    'python-prompt_toolkit>=3.0.36'
    'python-typing_extensions>=4.7.0'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-setuptools'
)
source=("https://files.pythonhosted.org/packages/source/c/click-repl/click_repl-$pkgver.tar.gz")
sha512sums=('de694e977097d81a272c73ecc5d5f41edd3621fecbecd45105fcf181ccddf9759b9aaf88b6e3bcbf106f95de54c848d6f96adedac5fc9b9f3a234e90e72c0366')

build() {
    cd "click_repl-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "click_repl-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
# vim:set ts=2 sw=2 et:
