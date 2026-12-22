# Maintainer: Rocky☆Star <rocky-star22@outlook.com>

pkgname=mg2a
pkgver=5.0
pkgrel=1
pkgdesc='Small, fast, and portable Micro Emacs-like editor (troglobit fork)'
arch=('x86_64')
url='https://github.com/troglobit/mg'
license=('Unlicense')
depends=('glibc' 'ncurses')
optdepends=(
    'ctags: for ctags navigation support'
    'cscope: for Cscope code browsing support'
    'git: for version control integration'
)
provides=('mg')
conflicts=('mg')
source=("https://github.com/troglobit/mg/releases/download/v$pkgver/mg-$pkgver.tar.gz")
sha256sums=('e72497b10a743e25b6e9bcb3f46b91ae2dcd3b3b25696d6c2a0c228bbc3e8cbf')

build() {
    cd "mg-$pkgver"
    ./configure \
        --prefix=/usr \
        --sysconfdir=/etc \
        --docdir="/usr/share/doc/$pkgname"
    make
}

package() {
    cd "mg-$pkgver"
    make DESTDIR="$pkgdir" install
}
