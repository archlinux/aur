# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=ButterflyPACK
pkgname=butterflypack-cuda
pkgver=5.1.0
pkgrel=2
pkgdesc="Mathematical software for rapidly solving large-scale dense linear systems with butterfly and low-rank compression (with CUDA)"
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
         'arpack'
         'parsec-cuda'
         'magma-cuda'
         'cuda'
         'nvidia-utils'
         'nccl')
makedepends=('cmake'
             'gcc-fortran'
             'pybind11')
optdepends=('python-mpi4py: run the Python interface on several MPI processes')
provides=("butterflypack=$pkgver")
conflicts=('butterflypack')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'magma-offset-precisions.patch'
        'device-gemm-before-sm80.patch'
        'parsec-5.patch')
sha256sums=('2da6962ae22cd1f136cf2b2982b6789f561bb455fadeb97c5b9df068f1139112'
            '1a9c3789fd0698b8d12b65efdb76679f4010a42e33b15cfad0c199ac6a90537e'
            'fac301ac1b659822a464024bf874772c6f785e4990bd54a1f1c208c8618e8feb'
            'a86e71d6687518f1c0b0264e5672ad24d2d7d10eb95a0cd3900662e1d1f2de3a')

prepare() {
  cd "$_name-$pkgver"
  # Install the Python interface into site-packages instead of /usr/lib
  sed -i '/install(TARGETS butterflypack_python/,/)/s/${CMAKE_INSTALL_LIBDIR}/${Python_SITEARCH}/;/FILES ${PY_SCRIPTS}/,/)/s/${CMAKE_INSTALL_LIBDIR}/${Python_SITEARCH}/' SRC/CMakeLists.txt
  # Load the Python interface's library from the module's own directory
  sed -i 's|os.path.abspath(__file__ + "/../../")|os.path.dirname(os.path.abspath(__file__))|' SRC/Py_BPACK_wrapper.py
  # Define the MAGMA offset helpers for each precision instead of the double complex ones in all four libraries
  patch -Np1 -i ../magma-offset-precisions.patch
  # MAGMA single precision uses sizeof_float, which MAGMA_utilities.f90 calls sizeof_real
  grep -rlZ sizeof_float . | xargs -0 sed -i 's/sizeof_float/sizeof_real/g'
  # Replace the FP64 tensor-core and cp.async instructions of the GPU backend's GEMM with ordinary ones before sm_80, which doesn't have them (ptxas stops on sm_75)
  patch -Np1 -i ../device-gemm-before-sm80.patch
  # Make the is_complex_scalar specialization inline, since GCC 16 exports it from every object that includes the header (multiple definitions when linking)
  sed -i 's/^template<> constexpr bool is_complex_scalar/template<> inline constexpr bool is_complex_scalar/' GPU_BACKEND/gpu_common/device_scalar.hpp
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
                        -Denable_examples=OFF
                        -DTPL_BLAS_LIBRARIES=/usr/lib/libblas.so
                        -DTPL_LAPACK_LIBRARIES=/usr/lib/liblapack.so
                        -DTPL_SCALAPACK_LIBRARIES=/usr/lib/libscalapack.so
                        "-DTPL_ZFP_LIBRARIES=/usr/lib/libzFORp.so;/usr/lib/libzfp.so"
                        -DTPL_ZFP_INCLUDE=/usr/include
                        -DCUDAToolkit_ROOT=/opt/cuda
                        -DCMAKE_CUDA_COMPILER=/opt/cuda/bin/nvcc
                        -DCMAKE_CUDA_ARCHITECTURES=all
                        -Denable_h2_gpu=ON
                        -DTPL_H2_MAGMA_LIBRARIES=/opt/cuda/targets/x86_64-linux/lib/libmagma.so
                        -DTPL_H2_MAGMA_INCLUDE_DIRS=/opt/cuda/targets/x86_64-linux/include
                        -DTPL_NCCL_LIBRARIES=/usr/lib/libnccl.so
                        -DTPL_NCCL_INCLUDE_DIRS=/usr/include
                        "-DTPL_ARPACK_LIBRARIES=/usr/lib/libparpack.so;/usr/lib/libarpack.so"
                        "-DTPL_MAGMA_LIBRARIES=/opt/cuda/targets/x86_64-linux/lib/libmagma.so;/opt/cuda/targets/x86_64-linux/lib/libcudart.so;/opt/cuda/targets/x86_64-linux/lib/libcublas.so;/opt/cuda/targets/x86_64-linux/lib/libcusparse.so"
                        "-DCMAKE_C_FLAGS=$CFLAGS -I/opt/cuda/targets/x86_64-linux/include"
                        "-DCMAKE_Fortran_FLAGS=$FFLAGS -ftrampoline-impl=heap"
                        -Wno-dev)
  cmake -S . -B build "${_cmake_options[@]}"
  cmake --build build
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 license.txt -t "$pkgdir"/usr/share/licenses/$pkgname/
  python -m compileall -o 0 -o 1 -s "$pkgdir" -p / "$pkgdir"/usr/lib/python3*/site-packages
}
