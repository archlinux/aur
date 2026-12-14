# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)
pkgname=enzyme
pkgver=0.0.315
pkgrel=1
pkgdesc="High-performance automatic differentiation of LLVM and MLIR."
arch=(x86_64)
url="https://enzyme.mit.edu"
license=('Apache-2.0 WITH LLVM-exception')
groups=()
depends=(llvm clang)
makedepends=(cmake)
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=()
install=
changelog=
source=("$pkgname-$pkgver.tar.gz::https://github.com/EnzymeAD/Enzyme/archive/v${pkgver}.tar.gz"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/EnzymeAD/Enzyme/v${pkgver}/LICENSE")
noextract=()
sha256sums=('67cf6718939dab8aedffdd966f0d0c3db06e68403ea8f92fe34c58356a357892'
            'f2db94d30c9657f2556732f3e80973d49fc4d093eede0a54ffda88152296f695')

build() {
    cmake -B build -S "Enzyme-$pkgver/enzyme" \
        -DCMAKE_BUILD_TYPE='None' \
        -DCMAKE_INSTALL_PREFIX='/usr' \
        -DLLVM_DIR='/usr/lib/cmake/llvm' \
        -DClang_DIR='/usr/lib/cmake/clang' \
        -Wno-dev
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
