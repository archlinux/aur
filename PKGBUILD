# Maintainer: Adrian Petrescu <adrian@apetre.sc>
# Contributor: algebro <algebro at tuta dot io>

pkgname=leela-zero
pkgver=0.17
pkgrel=2
pkgdesc="Go engine with no human-provided knowledge, modeled after the AlphaGo Zero paper."
arch=('x86_64')
url="https://github.com/leela-zero/leela-zero"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'zlib' 'boost-libs' 'opencl-icd-loader' 'qt5-base')
makedepends=('git' 'boost' 'opencl-headers' 'cmake')
optdepends=('opencl-driver: GPU acceleration')
install="$pkgname.install"
# The project has concluded; this is the final network (2021-02-15) and will never change
_network=0e9ea880fd3c4444695e8ff4b8a36310d2c03f7c858cadd37af3b76df1d1d15f
source=("${pkgname}::git+https://github.com/leela-zero/leela-zero#tag=v${pkgver}"
        "git+https://github.com/google/googletest.git"
        "git+https://github.com/eigenteam/eigen-git-mirror"
        "best-network.gz::https://zero.sjeng.org/networks/${_network}.gz")
noextract=('best-network.gz')
sha256sums=('3acad85d6d7a8dcfb5553f40f63628e5fdbc78c142d21417afd763eb41af68b0'
            'SKIP'
            'SKIP'
            '6937f00970b368c3a7f686f7152d3c0fc491a1ad580258c257de4d2bc58ac00d')

prepare() {
  cd $pkgname
  git submodule init
  git config submodule.gtest.url "$srcdir"/googletest
  git config submodule.src/Eigen.url "$srcdir"/eigen-git-mirror
  git -c protocol.file.allow=always submodule update gtest src/Eigen

  # Boost >= 1.87 requires C++17
  sed -i 's/set(CMAKE_CXX_STANDARD 14)/set(CMAKE_CXX_STANDARD 17)/' CMakeLists.txt
  # Append to our LDFLAGS rather than replacing them
  sed -i 's/set(CMAKE_EXE_LINKER_FLAGS "-flto -g")/set(CMAKE_EXE_LINKER_FLAGS "${CMAKE_EXE_LINKER_FLAGS} -flto -g")/' CMakeLists.txt
}

build() {
  cmake -B $pkgname/build -S $pkgname \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -Wno-dev
  cmake --build $pkgname/build --target leelaz

  cd $pkgname/autogtp
  qmake-qt5
  make
}

check() {
  # leelaz refuses OpenCL CPU devices unless asked for one by id, which the tests don't do,
  # so test a CPU-only build instead. Fixtures load relative to an in-tree build dir.
  cmake -B $pkgname/build-cpu -S $pkgname \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DUSE_CPU_ONLY=1 \
    -Wno-dev
  cmake --build $pkgname/build-cpu --target tests
  cd $pkgname/build-cpu
  ./tests
}

package() {
  install -Dm755 $pkgname/build/leelaz "$pkgdir"/usr/bin/leelaz
  install -Dm755 $pkgname/autogtp/autogtp "$pkgdir"/usr/bin/autogtp
  install -Dm644 best-network.gz "$pkgdir"/usr/share/leela-zero/networks/best-network.gz
}
