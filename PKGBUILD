# Maintainer: Rohit Goswami (HaoZeke) <rohit.goswami@aol.com>
pkgname=eon
pkgver=3.7.1
pkgrel=2
pkgdesc="Algorithms for long timescales and PES exploration (EON)"
arch=('x86_64')
url='https://github.com/TheochemUI/eOn'
license=('BSD-3-Clause')
depends=(
  'gcc-libs' 'libgfortran' 'glibc' 'blas' 'cblas' 'lapack' 'capnproto'
  'python' 'python-numpy' 'python-yaml' 'python-xxhash'
  # Upstream pyproject floors (eon-akmc 3.7.1)
  'python-readcon>=0.20.0'
  'python-readcon-db>=0.1.6'
  'python-eon-schema>=0.2.4'
  'python-vesin>=0.6.1'
)
makedepends=(
  'meson' 'meson-python' 'ninja' 'cmake' 'pkgconf' 'gcc-fortran' 'git'
  'rust' 'cargo' 'eigen' 'cbindgen' 'capnproto' 'patchelf'
  'python-build' 'python-installer' 'python-wheel'
)
# GitHub annotated tag archive (signed tag v3.7.1 -> commit 74f19102...)
source=("$pkgname-$pkgver.tar.gz::https://github.com/TheochemUI/eOn/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('69dc95c91631fb933c03cb1ff932d665ebb6a184592cc07770e18bbc0efd54b0')
# Rust staticlibs + LTO can break symbol visibility across crates
options=('!lto')

build() {
  cd "$srcdir/eOn-$pkgver"
  # Stop gitversion.py from walking into the packaging checkout for the hash
  export GIT_CEILING_DIRECTORIES="$srcdir"
  # Official release packaging path: meson-python wheel (pyproject pins
  # wrap_mode=forcefallback, with_rginstanton=true, install --skip-subprojects).
  python -m build --wheel --no-isolation \
    -Csetup-args=-Dwith_fortran=true \
    -Csetup-args=-Dwith_cuh2=true \
    -Csetup-args=-Dwith_tests=false \
    -Csetup-args=-Dwith_xtb=false \
    -Csetup-args=-Dwith_metatomic=false \
    -Csetup-args=-Dwith_serve=false \
    -Csetup-args=-Dwith_ase=false \
    -Csetup-args=-Dwith_mpi=disabled \
    -Csetup-args=-Dwith_rginstanton=true \
    -Csetup-args=-Dinstall_eon_server=true
}

package() {
  cd "$srcdir/eOn-$pkgver"
  export GIT_CEILING_DIRECTORIES="$srcdir"
  python -m installer --destdir="$pkgdir" dist/*.whl
  # Runtime shared libs from wraps land in the meson-python libs dir.
  # Strip absolute build-dir RUNPATH; keep $ORIGIN relative to that layout.
  local _pyver
  _pyver="$(python -c 'import sys; print("%d.%d" % (sys.version_info.major, sys.version_info.minor))')"
  local _mesonpy_rpath='$ORIGIN/../lib/python'"${_pyver}"'/site-packages/.eon_akmc.mesonpy.libs'
  patchelf --set-rpath "${_mesonpy_rpath}" "$pkgdir/usr/bin/eonclient"
  local _libsdir="$pkgdir/usr/lib/python${_pyver}/site-packages/.eon_akmc.mesonpy.libs"
  if [[ -d "$_libsdir" ]]; then
    find "$_libsdir" -maxdepth 1 -type f -name '*.so*' -print0 |
      while IFS= read -r -d '' so; do
        patchelf --set-rpath '$ORIGIN' "$so"
      done
  fi
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
