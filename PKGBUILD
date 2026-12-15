# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=auraview
pkgver=1.2.0
pkgrel=1
pkgdesc="A fast, distraction-free photo viewer."
arch=('any')
url="https://pypi.org/project/auraview/"
license=('MIT')
depends=('python' 'tk' 'python-pandas' 'python-piexif' 'python-pillow' 'python-pillow-heif' 'python-send2trash' 'python-tkcalendar' 'python-natsort')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('0122cb56f2ccf5d21ad3585c79c46492bfbe5657ee68392f6c1b768e9fa3eebd')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
