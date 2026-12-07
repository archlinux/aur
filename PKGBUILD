# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=trilinos-teuchos
pkgver=17.3.0
pkgrel=2
pkgdesc="Common tools for Trilinos: smart pointers, parameter lists, communicators, timers and BLAS/LAPACK wrappers (from Trilinos)"
arch=('x86_64')
_name=Trilinos
_repo="https://github.com/trilinos/$_name"
url="$_repo/tree/develop/packages/teuchos"
license=('BSD-3-Clause')
depends=('glibc'
         'libgcc'
         'libstdc++'
         'libquadmath'
         'openmpi'
         'kokkos'
         'magistrate'
         'boost-libs'
         'boost'
         'eigen'
         'valgrind'
         'binutils'
         'yaml-cpp'
         'qd'
         'arprec'
         'qt6-base'
         'blas'
         'lapack')
makedepends=('cmake'
             'python')
provides=('teuchos')
conflicts=('teuchos')
replaces=('teuchos')
_tag=trilinos-release-${pkgver//./-}
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/$_tag.tar.gz"
        "FindTPLQT.cmake")
sha256sums=('8094740da60bf75b675ad556ed00e337c8547be0dc9603893c4894f4abf0396b'
            'd34edc165b93b8750674b101f4157f257cc3b06bcf6716938dd29d11da5877a6')

prepare() {
  cd "$_name-$_tag"
  # Find Qt 6 for the QT TPL, since the finder shipped by Trilinos only accepts Qt 4, which Arch no longer ships
  cp "$srcdir/FindTPLQT.cmake" packages/teuchos/cmake/tpls/FindTPLQT.cmake
  # Use the compiler's built-in __float128 limits, since the quadmath.h FLT128 limits use the Q suffix, which needs GNU extensions that Trilinos turns off with CMAKE_CXX_EXTENSIONS=OFF
  sed -i -E 's/\bFLT128_(EPSILON|MIN|MAX)\b/__FLT128_\1__/g' packages/teuchos/core/src/Teuchos_ScalarTraits.hpp packages/teuchos/numerics/src/Teuchos_Details_Lapack128.cpp
  # Give each MPI rank its own magistrate checkpoint file in the StackedTimer test, since one rank truncating the shared file while the other reads it through mmap crashes with SIGBUS
  sed -i 's/"\(magistrate_[a-z_]*\)\.txt"/"\1_" + std::to_string(Teuchos::DefaultComm<int>::getComm()->getRank()) + ".txt"/g' packages/teuchos/comm/test/StackedTimer/stacked_timer.cpp
}

build() {
  cd "$_name-$_tag"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib -DCMAKE_BUILD_TYPE=None -DCMAKE_C_COMPILER=mpicc -DCMAKE_CXX_COMPILER=mpicxx -DBUILD_SHARED_LIBS=ON -DTrilinos_ENABLE_ALL_PACKAGES=OFF -DTrilinos_ENABLE_ALL_OPTIONAL_PACKAGES=OFF -DTrilinos_ENABLE_Fortran=OFF -DTrilinos_ENABLE_Teuchos=ON -DTrilinos_ENABLE_TeuchosKokkosCompat=ON -DTrilinos_ENABLE_TeuchosKokkosComm=ON -DTrilinos_INSTALL_TriBITS=OFF -DTrilinos_GENERATE_REPO_VERSION_FILE=OFF -DTrilinos_GENERATE_VERSION_DATE_FILES=OFF -DTeuchos_ENABLE_TESTS=ON -DTeuchos_ENABLE_EXAMPLES=ON -DTeuchos_ENABLE_FLOAT=ON -DTeuchos_ENABLE_LONG_DOUBLE=ON -DTeuchos_ENABLE_COMPLEX=ON -DTeuchos_INST_FLOAT=ON -DTeuchos_INST_COMPLEX_FLOAT=ON -DTeuchos_INST_COMPLEX_DOUBLE=ON -DTeuchos_ENABLE_THREAD_SAFE=ON -DTPL_ENABLE_MPI=ON -DTPL_ENABLE_Kokkos=ON -DTrilinos_ENABLE_magistrate=ON -DTPL_ENABLE_magistrate=ON -DTPL_ENABLE_BLAS=ON -DTPL_ENABLE_LAPACK=ON -DTPL_ENABLE_Boost=ON -DTPL_ENABLE_BinUtils=ON -DTPL_ENABLE_quadmath=ON -Dquadmath_INCLUDE_DIRS="$(gcc -print-file-name=include)" -DTPL_ENABLE_Pthread=ON -DTPL_ENABLE_Valgrind=ON -DValgrind_INCLUDE_DIRS=/usr/include/valgrind -DTPL_ENABLE_yamlcpp=ON -DTPL_ENABLE_QD=ON -DTPL_ENABLE_ARPREC=ON -DTPL_ENABLE_QT=ON -DTPL_ENABLE_Eigen=ON -DEigen_INCLUDE_DIRS=/usr/include/eigen3 -DMPI_EXEC_PRE_NUMPROCS_FLAGS=--oversubscribe -Wno-dev
  cmake --build build
}

check() {
  cd "$_name-$_tag"
  export PRTE_MCA_rmaps_default_mapping_policy=:oversubscribe
  ctest --test-dir build --output-on-failure
}

package() {
  cd "$_name-$_tag"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 packages/teuchos/LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
  rm -r "$pkgdir"/usr/include/TrilinosConfig.cmake "$pkgdir"/usr/include/Trilinos_version.h "$pkgdir"/usr/lib/cmake/Trilinos
  mv "$pkgdir"/usr/lib/external_packages "$pkgdir"/usr/lib/cmake/Teuchos/
  sed -i 's|/\.\./\.\./external_packages/|/../Teuchos/external_packages/|' "$pkgdir"/usr/lib/cmake/Teuchos*/Teuchos*Config.cmake
}
