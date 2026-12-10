# Maintainer: Cycatz <24320926+Cycatz@users.noreply.github.com>
pkgbase=wininfo
pkgname=(wininfo python-wininfo)
pkgver=0.4.1
pkgrel=1
pkgdesc="Which window is active, and the program in front, on Wayland and X11"
arch=(x86_64 aarch64)
url="https://github.com/Cycatz/wininfo"
license=(MIT)
makedepends=(cargo python-build python-installer python-maturin)
options=(staticlibs)
source=("$pkgbase-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('63af95955c71d309030fcc81860b4e154f48caf2424b0e887b7923937aabda38')

prepare() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release -p wininfo-cli -p wininfo-capi
  # The system libraries a program linking libwininfo.a needs too.
  cargo rustc --frozen --release -p wininfo-capi --crate-type staticlib \
    -- --print native-static-libs 2>&1 | sed -n 's/.*native-static-libs: //p' | tail -1 > native-libs
  cd crates/wininfo-python
  python -m build --wheel --no-isolation
}

package_wininfo() {
  pkgdesc+=" (CLI and C library)"
  depends=(glibc libgcc)
  optdepends=('wayland: Wayland backends')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/release/wininfo -t "$pkgdir/usr/bin"
  install -Dm644 crates/wininfo-capi/include/wininfo.h -t "$pkgdir/usr/include"
  install -Dm644 target/release/libwininfo.a -t "$pkgdir/usr/lib"
  local minor=${pkgver#*.}; minor=${minor%%.*}
  install -Dm755 target/release/libwininfo.so "$pkgdir/usr/lib/libwininfo.so.$pkgver"
  ln -s "libwininfo.so.$pkgver" "$pkgdir/usr/lib/libwininfo.so.0.$minor"
  ln -s "libwininfo.so.0.$minor" "$pkgdir/usr/lib/libwininfo.so"
  install -dm755 "$pkgdir/usr/lib/pkgconfig"
  cat > "$pkgdir/usr/lib/pkgconfig/wininfo.pc" <<PC
prefix=/usr
libdir=\${prefix}/lib
includedir=\${prefix}/include

Name: wininfo
Description: Which window is active, on any desktop
Version: $pkgver
Libs: -L\${libdir} -lwininfo
Libs.private: $(cat native-libs)
Cflags: -I\${includedir}
PC
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_python-wininfo() {
  pkgdesc+=" (Python module)"
  depends=(python glibc libgcc)
  optdepends=('wayland: Wayland backends')
  provides=(python-pywininfo)
  cd "$pkgbase-$pkgver"
  python -m installer --destdir="$pkgdir" crates/wininfo-python/dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
