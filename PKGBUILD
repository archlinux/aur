# Maintainer: dergigi <dergigi@pm.me>
pkgname=syncthing-observatory
pkgver=0.5.0
pkgrel=1
pkgdesc='Read-only dashboard for a Syncthing swarm'
arch=('any')
url='https://github.com/dergigi/syncthing-observatory'
license=('MIT' 'CC-BY-4.0')
depends=('python' 'bash' 'curl' 'systemd')
optdepends=('syncthing: local sync engine and API for the viewer and reporter'
            'chromium: standalone app window without Omarchy'
            'libnotify: launcher error notifications')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        launch
        syncthing-observatory.desktop
        syncthing-observatory-viewer.service)
sha256sums=('8f073a22d6d4059b321a8dc808f614edca15e2ec46de519ebebd9b73e9004a87'
            'c56ee1ba93d4f7fd12e89a3d6113045b86573084b099240ceab33a772d89eda9'
            '73691750c315e7e32b342c62b0ee6bc242a99e7a597708cf3293ceb0b316c6d5'
            'd73b3c5cbc841dbfbe986028ccaf21a324a6aac7cb77bba9d67c5fa1f2eb4522')

build() {
    cd "$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm755 "$srcdir/launch" "$pkgdir/usr/lib/$pkgname/launch"
    install -Dm644 "$srcdir/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
    install -Dm644 "$srcdir/$pkgname-viewer.service" "$pkgdir/usr/lib/systemd/user/$pkgname-viewer.service"
    install -Dm644 syncthing_observatory/web/observatory.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
