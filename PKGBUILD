# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=ButterflyPACK
pkgname=butterflypack
pkgver=5.1.0
pkgrel=2
pkgdesc="Mathematical software for rapidly solving large-scale dense linear systems with butterfly and low-rank compression"
arch=('x86_64')
url="https://github.com/liuyangzhuan/$_name"
license=('BSD-3-Clause-LBNL')
depends=('python'
         'python-numpy'
         'glibc'
         'libgcc'
         'libgfortran'
         'libgomp'
         'libstdc++'
         'openmpi'
         'blas'
         'lapack'
         'scalapack'
         'zfp'
         'fftw'
         'parsec')
makedepends=('cmake'
             'gcc-fortran'
             'pybind11')
checkdepends=('python-mpi4py'
              'python-george')
optdepends=('python-mpi4py: run the Python interface on several MPI processes')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'parsec-5.patch')
sha256sums=('2da6962ae22cd1f136cf2b2982b6789f561bb455fadeb97c5b9df068f1139112'
            'a86e71d6687518f1c0b0264e5672ad24d2d7d10eb95a0cd3900662e1d1f2de3a')

prepare() {
  cd "$_name-$pkgver"
  # Don't install the example programs into /usr/lib/EXAMPLE
  sed -i '/^install(TARGETS .* RUNTIME DESTINATION "${CMAKE_INSTALL_LIBDIR}\/EXAMPLE")/d' EXAMPLE/CMakeLists.txt
  # Install the Python interface into site-packages instead of /usr/lib
  sed -i '/install(TARGETS butterflypack_python/,/)/s/${CMAKE_INSTALL_LIBDIR}/${Python_SITEARCH}/;/FILES ${PY_SCRIPTS}/,/)/s/${CMAKE_INSTALL_LIBDIR}/${Python_SITEARCH}/' SRC/CMakeLists.txt
  # Load the Python interface's library from the module's own directory
  sed -i 's|os.path.abspath(__file__ + "/../../")|os.path.dirname(os.path.abspath(__file__))|' SRC/Py_BPACK_wrapper.py
  # Port the PaRSEC factorization to PaRSEC 5, and take a block's size only from the process that computed it (it crashed on several processes)
  patch -Np1 -i ../parsec-5.patch
}

build() {
  cd "$_name-$pkgver"
  local _cmake_options=(-DCMAKE_INSTALL_PREFIX=/usr
                        -DCMAKE_BUILD_TYPE=None
                        -DBUILD_SHARED_LIBS=ON
                        -DCMAKE_C_COMPILER=mpicc
                        -DCMAKE_CXX_COMPILER=mpicxx
                        -DCMAKE_Fortran_COMPILER=mpifort
                        -Denable_mpi=ON
                        -Denable_openmp=ON
                        -Denable_toplevel_openmp=ON
                        -Denable_parsec=ON
                        -Denable_python=ON
                        -Denable_fftw=ON
                        -DTPL_BLAS_LIBRARIES=/usr/lib/libblas.so
                        -DTPL_LAPACK_LIBRARIES=/usr/lib/liblapack.so
                        -DTPL_SCALAPACK_LIBRARIES=/usr/lib/libscalapack.so
                        "-DTPL_ZFP_LIBRARIES=/usr/lib/libzFORp.so;/usr/lib/libzfp.so"
                        -DTPL_ZFP_INCLUDE=/usr/include
                        "-DCMAKE_Fortran_FLAGS=$FFLAGS -ftrampoline-impl=heap"
                        -Wno-dev)
  cmake -S . -B build "${_cmake_options[@]}"
  cmake --build build
}

check() {
  cd "$_name-$pkgver"
  ln -sfn SRC_DOUBLE build/lib
  for _test in {1..16} 20; do TEST_NUMBER=$_test sh .ci_tests.sh; done
  sed 's/"--format" "2"/& "--use_parsec" "1"/' .ci_tests.sh > .ci_tests_parsec.sh
  TEST_NUMBER=4 sh -e .ci_tests_parsec.sh
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 license.txt -t "$pkgdir"/usr/share/licenses/$pkgname/
  python -m compileall -o 0 -o 1 -s "$pkgdir" -p / "$pkgdir"/usr/lib/python3*/site-packages
}
