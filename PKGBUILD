# Maintainer: Roland Leißa <roland.leissa@uni-goettingen.de>

pkgname=mim
_pkgname=mimir
pkgver=0.6
pkgrel=2
_commit=542855790e
pkgdesc='MimIR: a higher-order, dependently typed intermediate representation with plugins'
arch=('x86_64')
url='https://mimir.github.io/'
license=('MIT')
depends=('gcc-libs' 'glibc' 'python' 'unordered_dense')
makedepends=('cmake' 'ninja' 'clang')
optdepends=('clang: compile emitted LLVM IR and JIT regex matchers from Python')
source=("https://github.com/mimir/mimir/releases/download/v$pkgver/$_pkgname-$pkgver.tar.gz")
sha256sums=('5ad275ad263653c9ef01aff1f0dc8e5ff4f3f34d54d4a183e9e8b87cbf7879c0')

prepare() {
  # Fixed in fe 0.18.1; drop at the next mim release.
  sed -i 's/find_package(unordered_dense CONFIG REQUIRED)/find_package(unordered_dense CONFIG REQUIRED GLOBAL)/' \
    "$_pkgname-$pkgver/submodules/fe/CMakeLists.txt"
}

build() {
  # Log messages embed std::source_location paths.
  CXXFLAGS+=" -ffile-prefix-map=$srcdir/="
  cmake -S "$_pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF \
    -DFE_USE_SYSTEM_UNORDERED_DENSE=ON \
    -DMIM_GIT_HASH=$_commit \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$_pkgname-$pkgver/LICENSE.TXT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
