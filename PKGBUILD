# Maintainer: Shiny_Pachirisu <harman-bin@proton.me>
pkgname=iris-colors
pkgver=0.2.0
pkgrel=1
pkgdesc="semantic color scheme generator for linux ricing"
arch=('any')
url="https://github.com/Harman1307/iris"
license=('MIT')
depends=('python' 'python-pillow' 'python-numpy')
optdepends=('ffmpeg: extract frames from video wallpapers')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('17a589fc2df0c097d52e61cdc01bdb63a34eb333f8349e7703628696a30189c3')

build() {
    cd "$srcdir/iris-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/iris-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
