#Maintainer: Rongbo Wu <wurongbo2012@hotmail.com>

pkgname=fbgemm
pkgver=1.10.0
pkgrel=1
pkgdesc="Facebook General Matrix-Matrix Multiplication (CPU-Only)"
arch=('x86_64' 'aarch64')
url="https://github.com/pytorch/FBGEMM"
license=('BSD-3-Clause')

provides=('libfbgemm' 'libasmjit')
depends=(
'cpuinfo'
'blas'
)
makedepends=('git'
'cmake'
'gtest'
)
optdepends=(
'intel-mkl'
)
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz"
"asmjit-v1.17.tar.gz::https://github.com/asmjit/asmjit/archive/a3199e8857792cd10b7589ff5d58343d2c9008ea.tar.gz"
)
sha256sums=('SKIP'
'SKIP'
)

prepare() {
	cd FBGEMM-${pkgver}
	rm -rf external/asmjit external/cpuinfo
	ln -sr ../asmjit-a3199e8857792cd10b7589ff5d58343d2c9008ea external/asmjit
	mkdir -p external/cpuinfo
	cat > external/cpuinfo/CMakeLists.txt <<'EOF'
cmake_minimum_required(VERSION 3.13)
project(cpuinfo_wrapper LANGUAGES C)
find_package(cpuinfo CONFIG REQUIRED)
add_library(cpuinfo INTERFACE)
target_link_libraries(cpuinfo INTERFACE cpuinfo::cpuinfo)
EOF
	sed -i '/target_link_libraries(${BENCHNAME} BLAS::BLAS)/a\    target_include_directories(${BENCHNAME} PRIVATE /usr/include/openblas)' \
	bench/CMakeLists.txt
	build_args=(
  	-DFBGEMM_LIBRARY_TYPE=shared
  	-DPYTHON_EXECUTABLE=/usr/bin/python3
	)
	cmake -B build ${build_args[@]} .
}

build() {
	cd FBGEMM-${pkgver}
	cmake --build build -j
}

check() {
	cd FBGEMM-${pkgver}
	make -C build test
}

package() {
	cd FBGEMM-${pkgver}
	cmake --install build --prefix ${pkgdir}/usr
	install -D build/asmjit/libasmjit.a ${pkgdir}/usr/lib/libasmjit.a
	install -Dm644 LICENSE ${pkgdir}/usr/share/licenses/${pkgname}/LICENSE
}
