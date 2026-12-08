# Maintainer: Nikolas Koesling <nikolas@koesling.network>

pkgname=cxxcompression
pkgrel=1
pkgver=1.0.0
pkgdesc="Compressed C++ file streams and std::streambuf (zstd, lz4, snappy, gzip)"
url="https://gitlab.com/nikolask-cpp-libs/cxxcompression"
license=('MIT')
arch=('x86_64' 'aarch64')
depends=('zstd' 'lz4' 'snappy' 'zlib')
makedepends=('cmake')
source=("git+https://gitlab.com/nikolask-cpp-libs/cxxcompression.git#tag=v${pkgver}")

sha256sums=('SKIP')

prepare() {
    cd cxxcompression
    mkdir -p build
    cmake -DCMAKE_BUILD_TYPE=Release -DCLANG_FORMAT=OFF -DCOMPILER_WARNINGS=OFF -DCLANG_TIDY=OFF -DCPPCHECK=OFF -DBUILD_DOC=OFF -B build .
}

build() {
    cd cxxcompression
    cmake --build build
}

package() {
    cd cxxcompression
    cmake --install build --config Release --prefix "${pkgdir}/usr"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/$pkgname/LICENSE"
}
