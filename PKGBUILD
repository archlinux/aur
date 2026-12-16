# Maintainer: cam <cam@legitbiz.xyz>
pkgname=bettertui
pkgver=0.1.0
pkgrel=1
pkgdesc="Friendlier TUI and web dashboard for bettercap over its REST/WebSocket API"
arch=('any')
url="https://github.com/legitbizXYZ/bettertui"
license=('MIT')
depends=('bettercap' 'python' 'python-httpx' 'python-textual')
makedepends=('python-build' 'python-hatchling' 'python-installer' 'python-wheel')
optdepends=('python-websockets: live WebSocket event streaming')
source=("bettertui-0.1.0.tar.gz::https://github.com/legitbizXYZ/bettertui/archive/e16c0361842cf7536bf1dbe5060c56b517e8ea94.tar.gz")
sha256sums=('528a38163a47d026bf2e9830ba06562034a8ac2e06c9d14d7234a22d7bc7947a')

build() {
    cd "bettertui-e16c0361842cf7536bf1dbe5060c56b517e8ea94"
    python -m build --wheel --no-isolation
}

package() {
    cd "bettertui-e16c0361842cf7536bf1dbe5060c56b517e8ea94"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/bettertui/LICENSE"
    install -Dm0644 README.md "$pkgdir/usr/share/doc/bettertui/README.md"
}
