# Maintainer: coxackie <22049642+coxackie@users.noreply.github.com>
pkgname=cyllene
pkgver=0.1.1
pkgrel=1
pkgdesc='Headless C client library and CLI for local Jupyter kernels'
arch=('x86_64')
url='https://github.com/coxackie/cyllene'
license=('LGPL-3.0-or-later')
depends=('glibc>=2.36' 'libgcc' 'glib2>=2.76' 'json-glib>=1.10' 'zeromq>=4.3')
provides=('libcyllene.so' 'cyllene-public-api=0.1')
optdepends=('python-ipykernel: run Python code with the python3 kernel')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('741e67127554007ccf99245c11e8b8d707b906ec150b4a62348840aa3bdb22c9')

build() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr
}

package() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr DESTDIR="$pkgdir" install
}
