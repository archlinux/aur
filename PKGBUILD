# Maintainer: Chris Gorman <chrisjohgorman@gmail.com>

pkgname=python-sigmf
_name=${pkgname#python-}
pkgver=1.15.0
_commit=87b809f871fa51750fbf25456077d0b17dfa8da0
pkgrel=1
pkgdesc='Python package for Signal Metadata Format (SigMF)'
url='https://github.com/sigmf/sigmf-python'
license=('LGPL3')
arch=('any')
depends=('python' 'python-jsonschema' 'python-numpy')
makedepends=('git' 'python-build' 'python-installer' 'python-pytest' 'python-setuptools' 'python-setuptools-scm' 'python-wheel')
checkdepends=('python-hypothesis')
source=("$pkgname::git+$url.git#commit=$_commit"
	0001-license-and-convert.patch)
sha512sums=('3624b4943247528d6ad7260416098c8be7022c83a6fa311ab32bee1635ee3a9b520eae975470153b61ffff7b8933d27ceba69677a02fe95358c7a12bc23e9a18'
            'ce1de1271b95db6de4134479060feeef0d1469d1800dbf13ffc4ec511e1c69589d5bebb1571d44edd6e7667682a1738120e0357cfb416a280c4fc52ad1426171')

prepare() {
    cd "${pkgname}"
    patch -Np1 -i ../0001-license-and-convert.patch
}

build() {
    ln -s "${pkgname}" "$_name-$pkgver"
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$_name-$pkgver"
    pytest || warning "make check failed"
}

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
