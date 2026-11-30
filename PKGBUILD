# Maintainer: Hector <hsearaDOTatDOTgmailDOTcom>

pkgname=gromacs-plumed
pkgver=2026.4
pkgrel=1
pkgdesc='GROMACS molecular dynamics with extended PLUMED support.'
url='https://www.gromacs.org/'
license=('LGPL-2.1-only')
arch=('x86_64')
depends=('lapack' 'fftw' 'zlib' 'hwloc' 'gcc-libs' 'tinyxml2' 'muparser' 'plumed>=2.10.2')
optdepends=('perl: needed for demux.pl and xplor2gmx.pl')
makedepends=('cmake' 'ninja')
options=()
source=("https://gitlab.com/gromacs/gromacs/-/archive/v${pkgver}/gromacs-v${pkgver}.tar.gz")
sha256sums=('810a348ac682e8b20ec67c0685b0f7f8ec026940eab7934901dfb617d7c99efc')

# GPU backend: OFF, CUDA or SYCL (requires a compatible SYCL toolchain).
# Example: env _gpu=CUDA _cuda_sm=89 makepkg -si
: "${_gpu:=OFF}"
: "${_cuda_sm:=}"
# CUDA 13.5: GCC 16. Override with _cuda_gcc when needed.
: "${_cuda_gcc:=16}"

_build_common_flags=(
  -DGMX_HWLOC=ON
  -DGMX_EXTERNAL_TINYXML2=ON
  -DGMX_USE_MUPARSER=EXTERNAL
  -DGMX_USE_PLUMED=ON
  -DCMAKE_BUILD_TYPE=Release
  -DGMX_THREAD_MPI=OFF
  -DGMX_MPI=OFF
  -DGMX_DEFAULT_SUFFIX=OFF
  -DCMAKE_INSTALL_PREFIX=/opt/gromacs-plumed
  -DCMAKE_INSTALL_RPATH=/opt/gromacs-plumed/lib
  -DCMAKE_INSTALL_LIBDIR=lib
  -DBUILD_TESTING=OFF
  -DREGRESSIONTEST_DOWNLOAD=OFF
  -DGMX_BUILD_HELP=ON
  # For optimized FFTW:
  #-DGMX_BUILD_OWN_FFTW=ON
)

_cuda_flags=()
if [[ ${_gpu} == CUDA ]]; then
  depends+=('cuda')
  options+=('!lto')
  # Use system GCC when its major version matches; otherwise use versioned GCC.
  if [[ $(gcc -dumpversion) == "${_cuda_gcc}" ]]; then
    _cuda_cc=/usr/bin/gcc
    _cuda_cxx=/usr/bin/g++
  else
    makedepends+=("gcc${_cuda_gcc}")
    depends+=("gcc${_cuda_gcc}-libs")
    _cuda_cc="/usr/bin/gcc-${_cuda_gcc}"
    _cuda_cxx="/usr/bin/g++-${_cuda_gcc}"
  fi
  _cuda_flags+=(-DCMAKE_CUDA_HOST_COMPILER="${_cuda_cxx}")
  if [[ -n ${_cuda_sm} ]]; then
    _cuda_flags+=(-DCMAKE_CUDA_ARCHITECTURES="${_cuda_sm}")
  fi
fi

prepare() {
  cd "$srcdir/gromacs-v${pkgver}"
  rm -rf build-single build-double
  msg2 "Applying extended PLUMED patch"
  plumed patch -p -e gromacs-2026.0 --runtime || return 1
  if [[ -n $(find . -name '*.rej' -print -quit) ]]; then
    error "PLUMED patch produced rejected hunks"
    return 1
  fi
}

build() {
  cd "$srcdir/gromacs-v${pkgver}"
  if [[ ${_gpu} == CUDA ]]; then
    export CC="${_cuda_cc}" CXX="${_cuda_cxx}"
  fi

  msg2 "Building mixed precision (GPU=${_gpu})"
  cmake -S . -B build-single -G Ninja \
    "${_build_common_flags[@]}" -DGMX_GPU="${_gpu}" \
    -DGMX_BINARY_SUFFIX=_plumed -DGMX_LIBS_SUFFIX=_plumed \
    "${_cuda_flags[@]}"
  cmake --build build-single

  msg2 "Building double precision (CPU only)"
  cmake -S . -B build-double -G Ninja \
    "${_build_common_flags[@]}" -DGMX_DOUBLE=ON -DGMX_GPU=OFF \
    -DGMX_BINARY_SUFFIX=_plumed_d -DGMX_LIBS_SUFFIX=_plumed_d
  cmake --build build-double
}

check() {
  cd "$srcdir/gromacs-v${pkgver}"
  msg2 "Checking PLUMED command-line support"
  build-single/bin/gmx_plumed mdrun -h 2>&1 | grep -F -- '-plumed' || return 1
  build-double/bin/gmx_plumed_d mdrun -h 2>&1 | grep -F -- '-plumed' || return 1
}

package() {
  cd "$srcdir/gromacs-v${pkgver}"
  DESTDIR="$pkgdir" cmake --install build-single
  DESTDIR="$pkgdir" cmake --install build-double

  # Expose only the suffixed executables; keep other files isolated.
  install -d "$pkgdir/usr/bin"
  ln -s /opt/gromacs-plumed/bin/gmx_plumed "$pkgdir/usr/bin/gmx_plumed"
  ln -s /opt/gromacs-plumed/bin/gmx_plumed_d "$pkgdir/usr/bin/gmx_plumed_d"
}
