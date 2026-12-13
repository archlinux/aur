# Maintainer: Jeremy MountainJohnson <jay@jskier.com>
pkgname=python-supacsv
_name=supacsv
pkgver=0.1.2
pkgrel=1
pkgdesc="Fast SIMD-accelerated RFC 4180 CSV/TSV parser and encoder for Python (Rust core)"
arch=('x86_64' 'aarch64')
url="https://github.com/CyrusNuevoDia/supacsv"
license=('MIT')
depends=('python' 'glibc' 'libgcc')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-maturin' 'cargo')
checkdepends=('python-pytest' 'python-pytest-asyncio')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/py-v$pkgver.tar.gz")
sha256sums=('92df6575229bd35887d9e8dec850b87eaad308fc72cbe54d9d50fee1ee55c5e1')

prepare() {
  cd "$_name-py-v$pkgver/py"
  export RUSTUP_TOOLCHAIN=stable
  # upstream Cargo.lock still records the crate itself as 0.1.1
  sed -i '/^name = "supacsv"$/{n;s/^version = .*/version = "'"$pkgver"'"/}' Cargo.lock
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-py-v$pkgver/py"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-py-v$pkgver/py"
  local _site="$PWD/test-site"
  rm -rf "$_site"
  python -m installer --destdir="$_site" dist/*.whl
  local _pydir
  _pydir=$(python -c 'import sysconfig; print(sysconfig.get_path("platlib"))')
  PYTHONPATH="$_site$_pydir" python -m pytest -p no:cacheprovider tests
}

package() {
  cd "$_name-py-v$pkgver/py"
  python -m installer --destdir="$pkgdir" dist/*.whl
  # maturin's CycloneDX SBOM embeds the absolute build path
  sed -i "s|file://$srcdir/|file:///|g; s|$srcdir/||g" \
    "$pkgdir"/usr/lib/python3*/site-packages/$_name-$pkgver.dist-info/sboms/*.json
  install -Dm644 ../LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
