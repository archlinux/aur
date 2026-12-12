# Maintainer: Martino Pilia <martino.pilia@proton.me>

pkgbase=cujpegxl
pkgname=(cujpegxl python-cujpegxl)
pkgver=0.0.2
pkgrel=1
pkgdesc='CUDA GPU-accelerated JPEG XL encoder'
arch=(x86_64)
url='https://github.com/m-pilia/cujpegxl'
license=(BSD-3-Clause LicenseRef-NVIDIA-CUDA 'GPL-3.0-or-later WITH GCC-exception-3.1')
makedepends=(bazelisk git python python-installer)
# The hermetic Bazel toolchain ignores makepkg's compiler flags, so there is no
# debug info to split, and the static archive is kept because the shipped
# pkg-config and CMake files reference it.
options=(!debug staticlibs)
source=("$pkgbase-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('51e6bb92aea4df104317cf0b6939d1f8f391c4fc431f25f971b93851055d2830')

# Both targets are built in the release configuration (manylinux_2_28, every
# supported CUDA architecture), so they share one compiled library.
_targets=(//packaging:release_install_tree //python:wheel)

_bazel() {
  BAZELISK_HOME="$srcdir/bazelisk" bazelisk \
    --output_user_root="$srcdir/bazel" \
    --nohome_rc \
    --nosystem_rc \
    --max_idle_secs=60 \
    "$@"
}

prepare() {
  cd $pkgbase-$pkgver
  # Fetches the toolchains and dependencies, so that build() needs no network.
  _bazel build --nobuild "${_targets[@]}"
}

build() {
  cd $pkgbase-$pkgver
  _bazel build "${_targets[@]}"
  mkdir -p "$srcdir/dist"
  cp $(_bazel cquery --output=files "set(${_targets[*]})") "$srcdir/dist"
}

check() {
  cd $pkgbase-$pkgver
  _bazel test //python:wheel_test

  local _venv="$srcdir/test-env"
  rm -rf "$_venv"
  python -m venv --system-site-packages "$_venv"
  "$_venv/bin/python" -m installer "$srcdir"/dist/*.whl
  # The test only covers the bindings that do not need a GPU.
  "$_venv/bin/python" -I python/cujpegxl_test.py
}

package_cujpegxl() {
  pkgdesc+=' (library)'
  depends=(glibc nvidia-utils)
  provides=(libcujpegxl.so)

  install -d "$pkgdir/usr"
  bsdtar -xf "$srcdir/dist/install_tree.tar.gz" --no-same-owner -C "$pkgdir/usr"
}

package_python-cujpegxl() {
  pkgdesc+=' (Python bindings)'
  depends=(glibc nvidia-utils python)
  license+=(MIT)

  python -m installer --destdir="$pkgdir" "$srcdir"/dist/*.whl

  local _site_packages=$(python -c 'import site; print(site.getsitepackages()[0])')
  install -d "$pkgdir/usr/share/licenses"
  ln -s "$_site_packages/cujpegxl-$pkgver.dist-info/licenses" "$pkgdir/usr/share/licenses/$pkgname"
}
