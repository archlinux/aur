# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-dispatch from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-dispatch
_app=soroi-dispatch
pkgver=0.1.3
pkgrel=1
pkgdesc="Dispatch: a keyboard-only kanban board for Claude Code tasks that shows what each one needs from you"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('libnotify: desktop notifications when a task needs you')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('245d3ed836c759132981bea51c8959dc8c68a4795a61b9cbf3b7ae9552fd8aaa')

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
  install -Dm755 target/release/soroi-dispatch "$pkgdir/usr/bin/soroi-dispatch"
  install -Dm644 apps/soroi-dispatch/assets/soroi-dispatch.desktop "$pkgdir/usr/share/applications/soroi-dispatch.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-dispatch/assets/icons/soroi-dispatch-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-dispatch.png"
  done
  install -Dm644 apps/soroi-dispatch/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-dispatch.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-dispatch/assets/icons/soroi-dispatch-256.png "$pkgdir/usr/share/pixmaps/soroi-dispatch.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-dispatch/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
