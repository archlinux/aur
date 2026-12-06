# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: xduugu

pkgname="ofxstatement"
pkgver=0.9.4
pkgrel=1
pkgdesc="Tool to convert proprietary bank statement to OFX format, suitable for importing to GnuCash"
arch=("any")
url="https://github.com/kedder/ofxstatement"
license=("GPL")
depends=("python" "python-appdirs"
         "python-importlib-metadata"
         "python-setuptools")
makedepends=("python-build" "python-setuptools" "python-wheel" "python-installer")
source=("https://files.pythonhosted.org/packages/source/${pkgname::1}/$pkgname/$pkgname-$pkgver.tar.gz")
b2sums=('2a1c687fd9dda64d40a4da65189fcfb0e01f2d3849bd3538f1e4e2c48359604a63089e6237f1b842f583a01909aabc62ff302b675df1c85d9d54faa06d4a5a0f')

build(){
 cd "$pkgname-$pkgver"
 python -m build --wheel --no-isolation
}

package(){
 cd "$pkgname-$pkgver"
 python -m installer --destdir="$pkgdir" dist/*.whl
}
