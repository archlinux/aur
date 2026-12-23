# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=parsec
pkgver=5.0.2612
pkgrel=1
pkgdesc="Generic framework for architecture aware scheduling and management of micro-tasks on distributed many-core heterogeneous architectures"
arch=('x86_64')
url="https://github.com/ICLDisco/$pkgname"
license=('BSD-3-Clause-Open-MPI')
depends=('python'
         'glibc'
         'libgcc'
         'libgfortran'
         'libstdc++'
         'hwloc'
         'openmpi'
         'papi'
         'graphviz'
         'gd'
         'libxml2')
makedepends=('python-setuptools'
             'cython'
             'python-build'
             'python-installer'
             'python-wheel'
             'python-pandas'
             'cmake'
             'gcc-fortran'
             'bison'
             'flex'
             'perl'
             'valgrind')
checkdepends=('python-pytables'
              'python-networkx'
              'inetutils')
optdepends=('python-pandas: read PaRSEC traces as tables'
            'python-pytables: convert PaRSEC traces to HDF5')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgname-$pkgver.tar.gz"
        'use-python-build-installer.patch'
        'sde-cmake-config.patch')
sha256sums=('e4491c11ff5c10796a01244460e3986fe0836c2d4af31cbff333e85e131d157b'
            '304564e3c4bad619b25262e3b0463059287a0791e0946fc85e385413e5df97c0'
            '6bf72a72fe3b2f90c812b30efe89e38b1b8e46216909c9a2e74df92a0e908976')

prepare() {
  cd "$pkgname-$pkgname-$pkgver"
  # Build and install the pbt2ptt Python module with python-build and python-installer instead of pip
  patch -Np1 -i ../use-python-build-installer.patch
  # Install FindSDE.cmake and look for PAPI::SDE in PaRSECConfig.cmake, which libparsec links publicly
  patch -Np1 -i ../sde-cmake-config.patch
  # Use the setuptools version shipped by Arch
  sed -i '/^requires = \[/,/\]/s/"setuptools[<>=!~][^"]*"/"setuptools"/' tools/profiling/python/pyproject.toml.in
  # Use the Cython version shipped by Arch
  sed -i '/^requires = \[/,/\]/s/"Cython[<>=!~][^"]*"/"Cython"/' tools/profiling/python/pyproject.toml.in
  # Graphviz >= 3 gvRenderData() takes a size_t length
  sed -i 's/gvRenderData(\(gvc, [A-Za-z]*, "png", result\), length);/{ size_t len; gvRenderData(\1, \&len); *length = len; }/' tools/profiling/graph.c
  # Ignore the PAPI SDE counters once SDE is finalized: parsec_fini() frees the AUTO arena after it and waited forever for the lock SDE keeps
  sed -i 's/^    parsec_thread_sde_counters_t \*\(tls\|my\)_counters;$/&\n    if( NULL == parsec_papi_sde_handle ) return;/' parsec/papi_sde.c
  # Read the taskpool id from {tp: N}, as the DOT files now print it after the keys of the task
  sed -i 's/^\( *\)\.(?P<tpid>\[0-9\]+)  /\1.*{tp:\\s(?P<tpid>[0-9]+)/' tools/profiling/python/examples/parsec_dag.py
  # Let the writer wait before some versions: the recv_inplace test needs one received in the matrix, but a pending send or the slow reader could hold it for all of them
  sed -i '/check_all("the writer"/a\    if( 0 == (i \& 7) ) usleep(10 * READER_DELAY_US);' tests/dsl/dtd/dtd_test_recv_inplace.c
  # Point the Python tool symlinks in /usr/bin at /usr/libexec instead of the DESTDIR path
  sed -i 's|create_symlink \\$ENV{DESTDIR}${CMAKE_INSTALL_PREFIX}|create_symlink ${CMAKE_INSTALL_PREFIX}|' tools/profiling/python/CMakeLists.txt
}

build() {
  cd "$pkgname-$pkgname-$pkgver"
  local _cmake_options=(-DCMAKE_INSTALL_PREFIX=/usr
                        -DCMAKE_BUILD_TYPE=None
                        -DBUILD_SHARED_LIBS=ON
                        -DPARSEC_DIST_WITH_MPI=ON
                        -DPARSEC_GPU_WITH_LEVEL_ZERO=OFF
                        -DPARSEC_GPU_WITH_OPENCL=OFF
                        -DPARSEC_PROF_TRACE=ON
                        -DPARSEC_PROF_TRACE_SYSTEM="PaRSEC Binary Tracing Format"
                        -DPARSEC_PROF_PINS=ON
                        -DPARSEC_PROF_GRAPHER=ON
                        -DPARSEC_PROF_TRACE_SCHEDULING_EVENTS=ON
                        -DPARSEC_PROF_TRACE_ACTIVE_ARENA_SET=ON
                        -DPARSEC_PROF_TRACE_PTG_INTERNAL_INIT=ON
                        -DPARSEC_PROF_RUSAGE_EU=ON
                        -DBUILD_TESTING=ON
                        -DPARSEC_GPU_WITH_CUDA=OFF
                        -DPARSEC_GPU_WITH_HIP=OFF
                        -Wno-dev)
  cmake -S . -B build "${_cmake_options[@]}"
  cmake --build build
}

check() {
  cd "$pkgname-$pkgname-$pkgver"
  PRTE_MCA_rmaps_default_mapping_policy=:oversubscribe ctest --test-dir build --output-on-failure
}

package() {
  cd "$pkgname-$pkgname-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE.txt -t "$pkgdir"/usr/share/licenses/$pkgname/
}
