# Maintainer: Gowtham2003 <me at gowthamg dot com>

pkgname=yankit
pkgver=0.1.1
pkgrel=1
pkgdesc='Clipboard history for Wayland, made for KDE Plasma, with search and Lua scripts'
arch=('x86_64')
url='https://github.com/Gowtham2003/yankit'
license=('GPL-3.0-or-later' 'MIT')
depends=(
  'glibc'
  'layer-shell-qt'
  'libgcc'
  'libstdc++'
  'openssl'
  'qt6-base'
  'qt6-declarative'
  'qt6-svg'
)
makedepends=('cargo')
checkdepends=('dbus')
optdepends=(
  'fzf: choose entries in a terminal with "yankit pick"'
  'kwindowsystem: blur behind the "glass" style'
  'org.freedesktop.secrets: keep the key of an encrypted history'
  'tesseract: find images by the text in them'
  'tesseract-data-eng: English text in images'
)
install=$pkgname.install
# The C and C++ parts do not link with makepkg's LTO flags.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1fd4378a30b05a5fd05780249e941972bc44f9a2b760e19044fcbf02688375a8')

# Also keeps the folders of whoever builds it out of the programs.
_env() {
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  RUSTFLAGS+=" --remap-path-prefix=$(rustc --print sysroot)=/rust"
  RUSTFLAGS+=" --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=/cargo --remap-path-prefix=$srcdir=/build"
  export RUSTFLAGS CFLAGS+=" -ffile-prefix-map=$srcdir=/build" CXXFLAGS+=" -ffile-prefix-map=$srcdir=/build"
}

prepare() {
  cd "yankit-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "yankit-$pkgver"
  _env
  cargo build --frozen --release --workspace
}

check() {
  cd "yankit-$pkgver"
  _env
  cargo test --frozen --release --workspace
}

package() {
  cd "yankit-$pkgver"
  install -Dm755 -t "$pkgdir/usr/bin" target/release/{yankit,yankitd,yankit-ui}
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" data/yankitd.service
  install -Dm644 -t "$pkgdir/usr/share/applications" data/com.gowthamg.yankit.desktop
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md docs/GUIDE.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/examples" scripts/examples/*.lua
  install -Dm644 crates/yankit-ui/icons/phosphor/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.phosphor"
}
