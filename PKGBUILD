# Maintainer: sachesi <xsachesi@pm.me>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=meridian-agora
_name=agora
pkgver=0.3.2
pkgrel=1
pkgdesc='Software manager written in Rust'
arch=('x86_64' 'aarch64')
url='https://github.com/hexmoss-dev/agora'
license=('GPL-3.0-or-later')
depends=('meridian-desktop' 'appstream' 'glib2' 'dbus' 'fontconfig' 'wayland' 'libxkbcommon' 'vulkan-icd-loader' 'hicolor-icon-theme' 'libgcc' 'glibc')
makedepends=('cargo' 'just')
optdepends=(
  'packagekit: manage native system packages'
  'flatpak: browse and install Flatpak applications'
)
provides=('agora')
conflicts=('agora')
# ring compiles C code in; the Rust linker cannot read the objects makepkg's LTO produces.
options=('!lto')
source=("$_name-$pkgver.tar.gz::$url/archive/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('b3facacae9e8da000ea4b9dae32f0949a8da1012b300588f8cea6c6a5482d1fd')

prepare() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  LIBEXECDIR=/usr/lib/meridian cargo build --frozen --release
}

check() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  LC_ALL=C.UTF-8 LIBEXECDIR=/usr/lib/meridian cargo test --frozen
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" JUST_TEMPDIR="$srcdir" just prefix=/usr userunitdir="$pkgdir/usr/lib/systemd/user" install
  install -Dm644 packaging/fedora/90-agora.preset "$pkgdir/usr/lib/systemd/user-preset/90-agora.preset"
}
