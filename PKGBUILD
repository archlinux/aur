# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)
pkgname=enzyme
pkgver=0.0.320
pkgrel=1
pkgdesc="High-performance automatic differentiation of LLVM and MLIR."
arch=(x86_64)
url="https://enzyme.mit.edu"
license=('Apache-2.0 WITH LLVM-exception')
groups=()
depends=(llvm llvm-libs clang glibc libstdc++)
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
sha256sums=('eb7f416d80963fce84af9c06118ec04d1eb69a7c758fb4b2df3c6070a09f7ba6'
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
