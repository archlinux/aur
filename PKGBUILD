# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=trilinos-shards
pkgver=17.3.0
pkgrel=2
pkgdesc="Cell topology definitions and multi-dimensional array tools for finite element codes (from Trilinos)"
arch=('x86_64')
_name=Trilinos
_repo="https://github.com/trilinos/$_name"
url="$_repo/tree/develop/packages/shards"
license=('BSD-3-Clause')
depends=('glibc'
         'libgcc'
         'libstdc++')
makedepends=('cmake'
             'openmpi')
checkdepends=('trilinos-teuchos')
_tag=trilinos-release-${pkgver//./-}
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/$_tag.tar.gz")
sha256sums=('8094740da60bf75b675ad556ed00e337c8547be0dc9603893c4894f4abf0396b')

build() {
  cd "$_name-$_tag"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib -DCMAKE_BUILD_TYPE=None -DCMAKE_C_COMPILER=mpicc -DCMAKE_CXX_COMPILER=mpicxx -DBUILD_SHARED_LIBS=ON -DTrilinos_ENABLE_ALL_PACKAGES=OFF -DTrilinos_ENABLE_ALL_OPTIONAL_PACKAGES=OFF -DTrilinos_ENABLE_Fortran=OFF -DTrilinos_ENABLE_Shards=ON -DTrilinos_INSTALL_TriBITS=OFF -DTrilinos_GENERATE_REPO_VERSION_FILE=OFF -DTrilinos_GENERATE_VERSION_DATE_FILES=OFF -DShards_ENABLE_TESTS=ON -DShards_ENABLE_EXAMPLES=ON -DShards_ENABLE_Teuchos=ON -DTPL_ENABLE_Teuchos=ON -DTPL_ENABLE_MPI=ON -DMPI_EXEC_PRE_NUMPROCS_FLAGS=--oversubscribe -Wno-dev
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
  install -Dm644 packages/shards/LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
  rm -r "$pkgdir"/usr/include/TrilinosConfig.cmake "$pkgdir"/usr/include/Trilinos_version.h "$pkgdir"/usr/lib/cmake/Trilinos
  mv "$pkgdir"/usr/lib/external_packages "$pkgdir"/usr/lib/cmake/Shards/
  sed -i 's|/\.\./\.\./external_packages/|/../Shards/external_packages/|' "$pkgdir"/usr/lib/cmake/Shards/ShardsConfig.cmake
}
