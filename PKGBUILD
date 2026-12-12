# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=parsec
pkgname=parsec-sycl
pkgver=4.0.2411
pkgrel=1
pkgdesc="Generic framework for architecture aware scheduling and management of micro-tasks on distributed many-core heterogeneous architectures (with SYCL)"
arch=('x86_64')
url="https://github.com/ICLDisco/$_name"
license=('BSD-3-Clause-Open-MPI')
depends=('glibc'
         'libgcc'
         'libgfortran'
         'libstdc++'
         'hwloc'
         'openmpi'
         'papi'
         'graphviz'
         'gd'
         'libxml2'
         'python'
         'level-zero-loader'
         'intel-oneapi-compiler-dpcpp-cpp-runtime-libs')
makedepends=('cmake'
             'gcc-fortran'
             'bison'
             'flex'
             'perl'
             'intel-oneapi-dpcpp-cpp'
             'procps-ng'
             'level-zero-headers'
             'python-build'
             'python-installer'
             'python-setuptools'
             'cython'
             'python-pandas'
             'valgrind')
checkdepends=('python-pytables'
              'python-networkx')
optdepends=('python-pandas: read PaRSEC traces as tables'
            'python-pytables: convert PaRSEC traces to HDF5')
provides=("parsec=$pkgver")
conflicts=('parsec')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/$_name-$pkgver.tar.gz"
        'use-python-build-installer.patch'
        'sde-cmake-config.patch')
sha256sums=('8b2d7a3b556cd382fda2cd6dc326909bea290a4ff87e64025579c9a0f539eb95'
            '602834fbc4ca080af6e31ca942301b89ae0d33089421bc9f9ce70b81d004e170'
            '40f836f4246c04a043cee49f371e8f5eb06a55f6ec8c7d9360c7a97a46eff7ca')

prepare() {
  cd "$_name-$_name-$pkgver"
  # Build and install the pbt2ptt Python module with python-build and python-installer instead of pip
  patch -Np1 -i ../use-python-build-installer.patch
  # Install FindSDE.cmake and look for PAPI::SDE in PaRSECConfig.cmake, which libparsec links publicly
  patch -Np1 -i ../sde-cmake-config.patch
  # Graphviz >= 3 gvRenderData() takes a size_t length
  sed -i 's/gvRenderData(\(gvc, [A-Za-z]*, "png", result\), length);/{ size_t len; gvRenderData(\1, \&len); *length = len; }/' tools/profiling/graph.c
  # Point the Python tool symlinks in /usr/bin at /usr/libexec instead of the DESTDIR path
  sed -i 's|create_symlink \\$ENV{DESTDIR}${CMAKE_INSTALL_PREFIX}|create_symlink ${CMAKE_INSTALL_PREFIX}|' tools/profiling/python/CMakeLists.txt
  # With PARSEC_PROF_TRACE, the Level Zero module still uses the PARSEC_PROFILE_LEVEL_ZERO_TRACK_* flags that PaRSEC renamed to PARSEC_PROFILE_GPU_TRACK_*, as the CUDA and HIP modules use them
  sed -i 's/PARSEC_PROFILE_LEVEL_ZERO_TRACK_/PARSEC_PROFILE_GPU_TRACK_/g' parsec/mca/device/level_zero/device_level_zero_module.c
  # Declare parsec_device_level_zero_one_profiling_stream_per_gpu_stream extern in the header like the CUDA module does, or GCC >= 10 (-fno-common) fails with a multiple definition when linking libparsec
  sed -i 's/^int parsec_device_level_zero_one_profiling_stream_per_gpu_stream;/extern &/' parsec/mca/device/level_zero/device_level_zero_internal.h
  # LEVEL_ZERO_ROOT_DIR=/usr is passed to cmake because the pkg-config fallback of Findlevel-zero.cmake hands find_library() the path of libze_loader.so as a search directory and never finds it
  # SYCL_INCLUDE_DIR is passed to cmake because FindDPCPP.cmake only looks for sycl.hpp in include/ and include/sycl/CL/, and oneAPI ships it in include/sycl/
  # LIBRARY_PATH from setvars.sh is unset before cmake, or gfortran reports its versioned oneAPI directories as implicit link directories and PaRSEC exports them as -L flags in parsec.pc and PaRSECTargets.cmake, which break at the next oneAPI update
}

build() {
  cd "$_name-$_name-$pkgver"
  source /opt/intel/oneapi/setvars.sh
  unset LIBRARY_PATH
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DBUILD_SHARED_LIBS=ON -DPARSEC_DIST_WITH_MPI=ON -DPARSEC_GPU_WITH_LEVEL_ZERO=ON -DLEVEL_ZERO_ROOT_DIR=/usr -DSYCL_INCLUDE_DIR="$CMPLR_ROOT/include/sycl" -DPARSEC_GPU_WITH_OPENCL=OFF -DPARSEC_PROF_TRACE=ON -DPARSEC_PROF_TRACE_SYSTEM="PaRSEC Binary Tracing Format" -DPARSEC_PROF_PINS=ON -DPARSEC_PROF_GRAPHER=ON -DPARSEC_PROF_TRACE_SCHEDULING_EVENTS=ON -DPARSEC_PROF_TRACE_ACTIVE_ARENA_SET=ON -DPARSEC_PROF_TRACE_PTG_INTERNAL_INIT=ON -DPARSEC_PROF_RUSAGE_EU=ON -DBUILD_TESTING=OFF -DPARSEC_GPU_WITH_CUDA=OFF -DPARSEC_GPU_WITH_HIP=OFF -Wno-dev
  cmake --build build
}

package() {
  cd "$_name-$_name-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE.txt -t "$pkgdir"/usr/share/licenses/$pkgname/
}
