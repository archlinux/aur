# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=stirl
pkgver=0.1.0
pkgrel=1
pkgdesc="Window switcher for Sway that finds windows by the processes running inside them"
arch=(any)
url="https://gitlab.com/bullbytes/stirl"
license=(AGPL-3.0-or-later)
depends=(fuzzel python sway)
source=("$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
b2sums=('2d382611ba56f2d386020bc2d2556fb936d307a4767e8c65c89418f8177505e73bd11d24ffe89c3b1d988bae0a365f4754ada5e577c4b93b4c65df1c8218b060')

check() {
    cd "$pkgname-v$pkgver"
    python -m unittest
}

package() {
    cd "$pkgname-v$pkgver"
    install -Dm755 stirl     "$pkgdir/usr/bin/stirl"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE   "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
