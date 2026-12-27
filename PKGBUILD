# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=STRUMPACK
pkgname=${_name,,}
pkgver=8.1.0
pkgrel=2
pkgdesc="STRUctured Matrix PACKage: sparse direct solver and preconditioner with hierarchical low-rank compression"
arch=('x86_64')
url="https://github.com/pghysels/$_name"
license=('BSD-3-Clause-LBNL')
depends=('glibc'
         'libgcc'
         'libgfortran'
         'libgomp'
         'libstdc++'
         'openmpi'
         'blas'
         'lapack'
         'scalapack'
         'metis'
         'parmetis'
         'scotch'
         'zfp'
         'butterflypack'
         'combblas'
         'sz'
         'zstd'
         'papi')
makedepends=('cmake'
             'gcc-fortran')
_mm='https://www.cise.ufl.edu/research/sparse/MM'
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "$_mm/Bai/rdb968.tar.gz"
        "$_mm/CPM/cz10228.tar.gz"
        "$_mm/DRIVCAV/cavity16.tar.gz"
        "$_mm/HB/bcsstk28.tar.gz"
        "$_mm/HB/bcsstm08.tar.gz"
        "$_mm/HB/gemat11.tar.gz"
        "$_mm/HB/sherman4.tar.gz"
        "$_mm/Oberwolfach/t2dal.tar.gz"
        "$_mm/Pothen/mesh3e1.tar.gz"
        "$_mm/TKK/cbuckle.tar.gz"
        "$_mm/TOKAMAK/utm300.tar.gz"
        'hss-extract-empty-blocks.patch'
        'deterministic-symmetrize.patch'
        'gmres-verify-backward-error.patch'
        'finite-safe-backward-error.patch'
        'hodlr-dense-f11-fallback.patch'
        'papi-support.patch'
        'cmake-config-dependencies.patch')
sha256sums=('f86a05d3ad9e87ad8a6e1008d15bf3e628f133bfe0a52d4268354a342cbe03d0'
            'ee6e2b85a8bd0f13bacd3ac8e16bc29b7548e99952143f1448fbf865d8cb4a2d'
            'eb7df6302572a0c5077ec0e1061670d7f5f42467408103bc849d4a1257512622'
            'a0a77c23c51a8779e872299c1a6b729b19eb4c598e4712891625dd6947d2c989'
            '4c84780a718264d5415e415cae22104fdc59a4b155a22c601c49bdbbdf060c71'
            'e7d67cf37132ca51b1a281f498c0dfd5060a058be67c36c6e1d7db4ddb2ac9a7'
            '20904fa274cb71fac11b8eb30467c46c72e651b0caf2d082e75f841d86710d03'
            '2dd9fd2beffbddcc569992d20cd623e6e62c6499443373e00a14982728a84579'
            '3b3f787c39ef27a7d49010b87d9c13ba4e10f39bc72c4b5f633cf94bfa010ae1'
            '3807962b6697d4292b6576ec71a15f3319998f1acd5a0e216fe7e8996dafdade'
            '81b3f63df8c30ca5c35c16b1cfca8c8f8195b8ceea2716865db499e8f23b1c68'
            '38ca1ca01b8e91a15559d6cad51f35cb9287207b61ad8698d39f34e9b6e6b226'
            'fed3b23167887d696260156d03f51d0404392223d32a31f0f7f59656ccd3244b'
            'a0aab8a5c4cd28cbcb40b0be1552ff2cbb7ae6a457113170b1a0b24befbdf351'
            'f552ce3c417d394be1da6ae657296c5a9a19779d644acdddcf4c92184da68358'
            '96a558eeedf13918bc4078fa4d5e9594f90e62564d0ac5d1683a3c2a54e838d4'
            '37492c752bc17b17aa940be4a11c59bc564c0d417921b29df0103ec5ee2a8bf8'
            'bf96b3c2677d5b6316f2f6f46091a4bc3528b69e917bd8b21ff15bb9c0b2a127'
            '79cb3129f22511055e2f9ded756867b8c3e78071b59d97b747e2eec164a06a23')

prepare() {
  cd "$_name-$pkgver"
  # Don't index an empty vector in the distributed HSS extraction (trips _GLIBCXX_ASSERTIONS in SPARSE_mpi_24 and SPARSE_mpi_31)
  patch -Np1 -i ../hss-extract-empty-blocks.patch
  # Sort the entries that pad the sparsity pattern, so the ordering no longer depends on the thread timing (random SPARSE_seq_27 and SPARSE_seq_77 failures)
  patch -Np1 -i ../deterministic-symmetrize.patch
  # Check the componentwise backward error after GMRES: restart GMRES while it still decreases, then fall back to iterative refinement if GMRES stagnates, since left-preconditioned GMRES stops on the preconditioned residual (SPARSE_mpi_22 and SPARSE_mpi_2)
  patch -Np1 -i ../gmres-verify-backward-error.patch
  # Count a non-finite row as an infinite backward error instead of letting std::max skip it, so a diverged (NaN) solution isn't taken as converged and the GMRES fallback restores the previous one (SPARSE_HODLR_mpi_1)
  patch -Np1 -i ../finite-safe-backward-error.patch
  # Check the HODLR factorization of each front's F11 with random vectors and use a dense LU with partial pivoting when it is inaccurate, since the HODLR factorization doesn't pivot and its inverse is wrong for the ill-conditioned separators the METIS 5.2.1 ordering gives cavity16 (SPARSE_HODLR_mpi_1)
  patch -Np1 -i ../hodlr-dense-f11-fallback.patch
  # Make TPL_ENABLE_PAPI work: find and link PAPI and define STRUMPACK_USE_PAPI, which CMake never did, and port the counters from PAPI_flops(), removed in PAPI 6, to PAPI_flops_rate()
  patch -Np1 -i ../papi-support.patch
  # find_dependency() SZ3 and CombBLAS in the installed CMake config, since the exported strumpack target links SZ3::SZ3 and CombBLAS::CombBLAS and find_package(STRUMPACK) fails without them
  patch -Np1 -i ../cmake-config-dependencies.patch
  # ButterflyPACK 5.0.0 merged its per-precision libraries into the single ButterflyPACK::butterflypack target
  sed -i '/^if(ButterflyPACK_FOUND)/,/^endif()/{/ButterflyPACK::[sdc]butterflypack$/d;s/ButterflyPACK::zbutterflypack)/ButterflyPACK::butterflypack)/}' CMakeLists.txt
  # Set PAPI_LIBRARIES from PAPI_LIBRARY instead of METIS_LIBRARY in the bundled FindPAPI.cmake, which shadows PaRSEC's when PaRSECConfig.cmake (pulled in by ButterflyPACK) looks for PAPI
  sed -i '/^  set(PAPI_LIBRARIES /s/\${METIS_LIBRARY}/${PAPI_LIBRARY}/' cmake/Modules/FindPAPI.cmake
}

build() {
  cd "$_name-$pkgver"
  export COMBBLASAPP_DIR=/usr/include/CombBLAS/Applications
  local _cmake_options=(-DCMAKE_INSTALL_PREFIX=/usr
                        -DCMAKE_BUILD_TYPE=None
                        -DBUILD_SHARED_LIBS=ON
                        -DSTRUMPACK_USE_MPI=ON
                        -DSTRUMPACK_USE_OPENMP=ON
                        -DTPL_ENABLE_PARMETIS=ON
                        -DTPL_ENABLE_SCOTCH=ON
                        -DTPL_ENABLE_PTSCOTCH=ON
                        -DTPL_ENABLE_ZFP=ON
                        -DTPL_ENABLE_SZ3=ON
                        -DTPL_ENABLE_PAPI=ON
                        -DTPL_ENABLE_COMBBLAS=ON
                        -DTPL_ENABLE_SLATE=OFF
                        -DTPL_ENABLE_BPACK=ON
                        -DTPL_SCALAPACK_LIBRARIES=/usr/lib/libscalapack.so
                        -Wno-dev)
  cmake -S . -B build "${_cmake_options[@]}"
  cmake --build build
}

check() {
  cd "$_name-$pkgver"
  ln -sf "$srcdir"/rdb968 "$srcdir"/cz10228 "$srcdir"/cavity16 "$srcdir"/bcsstk28 "$srcdir"/bcsstm08 "$srcdir"/gemat11 "$srcdir"/sherman4 "$srcdir"/t2dal "$srcdir"/mesh3e1 "$srcdir"/cbuckle "$srcdir"/utm300 build/test/
  SCOTCH_DETERMINISTIC=1 ctest --test-dir build --output-on-failure
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
