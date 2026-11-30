# Maintainer: Hector <hsearaDOTatDOTgmailDOTcom>
# Maintainer: Vedran Miletic <vedran AT miletic DOT net>

pkgname=gromacs
pkgver=2026.4
pkgrel=2
pkgdesc='A versatile molecular dynamics simulation package with optional native PLUMED support.'
url='https://www.gromacs.org/'
license=('LGPL-2.1-only')
arch=('x86_64')
depends=('lapack' 'fftw' 'zlib' 'hwloc' 'gcc-libs' 'tinyxml2' 'muparser')
optdepends=('plumed: enhanced sampling and collective variables'
            'perl: needed for demux.pl and xplor2gmx.pl')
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
  -DCMAKE_INSTALL_PREFIX=/usr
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
}

build() {
  cd "$srcdir/gromacs-v${pkgver}"
  if [[ ${_gpu} == CUDA ]]; then
    export CC="${_cuda_cc}" CXX="${_cuda_cxx}"
  fi

  msg2 "Building mixed precision (GPU=${_gpu})"
  cmake -S . -B build-single -G Ninja \
    "${_build_common_flags[@]}" -DGMX_GPU="${_gpu}" \
    "${_cuda_flags[@]}"
  cmake --build build-single

  msg2 "Building double precision (CPU only)"
  cmake -S . -B build-double -G Ninja \
    "${_build_common_flags[@]}" -DGMX_DOUBLE=ON -DGMX_GPU=OFF
  cmake --build build-double
}

check() {
  cd "$srcdir/gromacs-v${pkgver}"
  msg2 "Checking native PLUMED support"
  build-single/bin/gmx mdrun -h 2>&1 | grep -F -- '-plumed' || return 1
  build-double/bin/gmx_d mdrun -h 2>&1 | grep -F -- '-plumed' || return 1
}

package() {
  cd "$srcdir/gromacs-v${pkgver}"
  DESTDIR="$pkgdir" cmake --install build-single
  DESTDIR="$pkgdir" cmake --install build-double

  install -Dm644 /dev/stdin "$pkgdir/etc/profile.d/gromacs.sh" <<'PROFILE'
[ -r /usr/bin/GMXRC.bash ] && . /usr/bin/GMXRC.bash
if [ -r /usr/lib/libplumedKernel.so ]; then
  export PLUMED_KERNEL="${PLUMED_KERNEL:-/usr/lib/libplumedKernel.so}"
fi
PROFILE

  install -Dm644 /dev/stdin "$pkgdir/etc/profile.d/gromacs.csh" <<'PROFILE'
if ( -r /usr/bin/GMXRC.csh ) then
  source /usr/bin/GMXRC.csh
endif
if ( ! $?PLUMED_KERNEL && -r /usr/lib/libplumedKernel.so ) then
  setenv PLUMED_KERNEL /usr/lib/libplumedKernel.so
endif
PROFILE
}
