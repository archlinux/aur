# Maintainer: Liviu Nicoara <lnicoara at thinkoid dot org>

pkgname=anselm-cc-git
pkgver=r160.5e0692b
pkgrel=1
pkgdesc="Anselm's C Compiler: C89 compiler written in C89 targeting native LP64"
arch=('x86_64' 'aarch64')
url="https://github.com/thinkoid/anselm-cc"
license=('WTFPL')
depends=('glibc' 'gcc')
makedepends=('git')
optdepends=('clang: alternative preprocessor/linker via ANSELM_CC_CPP/ANSELM_CC_CC')
provides=('anselm-cc')
conflicts=('anselm-cc')
source=("anselm-cc::git+https://github.com/thinkoid/anselm-cc.git")
sha256sums=('SKIP')

pkgver() {
    cd anselm-cc
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
    make -C anselm-cc PREFIX=/usr CFLAGS='-std=c89 -O2'
}

check() {
    make -C anselm-cc PREFIX=/usr check
}

package() {
    make -C anselm-cc PREFIX=/usr DESTDIR="$pkgdir" install
    install -Dm644 anselm-cc/LICENSE \
            "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 anselm-cc/docs/GUARANTEES.md \
            "$pkgdir/usr/share/doc/$pkgname/GUARANTEES.md"
}
