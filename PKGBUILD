# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-mcp from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-mcp
_app=soroi-mcp
pkgver=0.1.0
pkgrel=1
pkgdesc="MCP server for the Soroi Desktop apps: Claude finds files, checks disk space, updates apps, adds Dispatch tasks and looks through videos"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc')
optdepends=('ffmpeg: frames and subtitles of videos')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('e3e558861c84178ccb15f6165efe834ee50b5503555658a9959e4b66e76d93b7')

prepare() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p "$_app"
}

check() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen -p "$_app"
}

package() {
  cd "soroi-desktop-$_app-v$pkgver"
  install -Dm755 target/release/soroi-mcp "$pkgdir/usr/bin/soroi-mcp"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-mcp/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
