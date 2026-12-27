# Maintainer: coxackie <22049642+coxackie@users.noreply.github.com>
pkgname=cyllene
pkgver=0.1.0
pkgrel=1
pkgdesc='Headless C client library and CLI for local Jupyter kernels'
arch=('x86_64')
url='https://github.com/coxackie/cyllene'
license=('LGPL-3.0-or-later')
depends=('glibc>=2.36' 'libgcc' 'glib2>=2.76' 'json-glib>=1.10' 'zeromq>=4.3')
provides=('libcyllene.so' 'cyllene-public-api=0.1')
optdepends=('python-ipykernel: run Python code with the python3 kernel')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('4f54440ca8135659ec1a480392f3fe479fa0e054362381b8943bdb48b899d7f9')

build() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr
}

package() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr DESTDIR="$pkgdir" install
}
