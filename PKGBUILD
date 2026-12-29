# Maintainer: Marcel W. Wysocki <maci.stgn@gmail.com>

pkgname=xdg-desktop-portal-generic
pkgver=4.2.0
pkgrel=1
pkgdesc='Generic XDG desktop portal backend for Wayland compositors (experimental, see .install notes)'
arch=('x86_64')
url='https://github.com/lamco-admin/xdg-desktop-portal-generic'
license=('MIT' 'Apache-2.0')
depends=('xdg-desktop-portal' 'pipewire' 'libxkbcommon' 'wayland')
makedepends=('cargo' 'clang' 'pkgconf')
# libspa-sys builds a C shim; GCC LTO objects in it can't be resolved by the
# linker rustc uses (undefined spa_buffer_find_meta_data_libspa_rs).
# options=('!lto') stops makepkg from adding LTOFLAGS, but it does not remove
# -flto if the builder already has it in CFLAGS, CXXFLAGS or LDFLAGS.
options=('!lto')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        '0001-fix-input-capture-for-deskflow-on-wayland.patch')
sha256sums=('9e8d2fb76ca8f130e9a35d61e6253a6803284a5e625067528bd1e8640b01beb9'
            '8c6391f10aeaa444dd089062a61ae8132d0166156aced5eec947ac442f29db86')

_strip_lto() {
  # Drop -flto / -flto=... so the libspa-sys C shim is ordinary object code.
  local _var _tok _out
  for _var in CFLAGS CXXFLAGS LDFLAGS; do
    _out=
    for _tok in ${!_var}; do
      case $_tok in
        -flto|-flto=*) ;;
        *) _out="${_out:+$_out }$_tok" ;;
      esac
    done
    printf -v "$_var" '%s' "$_out"
  done
  export CFLAGS CXXFLAGS LDFLAGS
}

prepare() {
  cd "$pkgname-$pkgver"
  patch -Np1 -i "../0001-fix-input-capture-for-deskflow-on-wayland.patch"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  _strip_lto
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

check() {
  _strip_lto
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --release --frozen -- --test-threads=1
}

package() {
  cd "$pkgname-$pkgver"
  # Arch package etiquette: avoid /usr/libexec. Other portal backends and
  # xdg-desktop-portal itself install the binary directly under /usr/lib.
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/lib/$pkgname"
  install -Dm644 data/generic.portal "$pkgdir/usr/share/xdg-desktop-portal/portals/generic.portal"
  install -Dm644 data/org.freedesktop.impl.portal.desktop.generic.service \
    "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.generic.service"
  install -Dm644 "data/$pkgname.service" "$pkgdir/usr/lib/systemd/user/$pkgname.service"
  sed -i "s|/usr/libexec/$pkgname|/usr/lib/$pkgname|g" \
    "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.generic.service" \
    "$pkgdir/usr/lib/systemd/user/$pkgname.service"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
