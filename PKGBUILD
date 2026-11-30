# Maintainer: Marco Ziliani (rylos)
pkgname=ryface-git
_pkgname=ryface
pkgver=0.8.0.r0.g0000000
pkgrel=1
pkgdesc='Windows Hello-style face login in pure Rust: IR liveness, neural recognition on the CPU (development version)'
arch=(x86_64 aarch64)
url='https://github.com/rylos/ryface'
license=('MIT OR Apache-2.0')
depends=(pam dbus polkit gcc-libs glibc)
makedepends=(cargo git)
provides=(ryface)
conflicts=(ryface)
install=ryface.install
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p ryface -p ryfaced -p pam_ryface
}

package() {
  cd "$_pkgname"
  cargo xtask install --prefix /usr --destdir "$pkgdir" --no-build --systemd yes --pam-configs no
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 models/LICENSE.* models/MODELS.md -t "$pkgdir/usr/share/licenses/$pkgname/models/"
}
