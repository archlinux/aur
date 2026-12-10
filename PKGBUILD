# Maintainer: Sokpiseth Thin <sokpiseth.thin@gmail.com>
pkgname=rustzone
pkgver=0.7.15
pkgrel=1
pkgdesc="Native student client for DMU LearningZone"
arch=('x86_64')
url="https://github.com/qwlp/rustzone"
license=('MIT')
# Native TLS objects do not link reliably with makepkg's C/C++ LTO flags.
options=('!lto')
depends=(
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'xdg-utils'
)
makedepends=('cargo' 'clang' 'git' 'pkgconf')
optdepends=(
  'chromium: 1-click DMU SSO sign-in popup'
  'libsecret: store DMU credentials in the system keyring'
  'libnotify: desktop notifications for new grades, slides, and announcements'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('84e1cfd42d537de4659bcb0dee7313df67fc033f13b83d381ba0910cf6010571')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "packaging/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
  install -Dm644 "packaging/$pkgname.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
