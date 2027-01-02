# Maintainer: Kaarel <github.com/kaareloun>
# Builds roundtrip from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-roundtrip
_app=roundtrip
pkgver=0.2.0
pkgrel=1
pkgdesc="See a project's HTTP API: endpoints, inputs to try and flows, kept up to date by your AI agent"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('git: one project for all worktrees of a repository')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('34eef8c421c69aa661b6de26a9d1ef7f33cddb881747ef10aabc4c2e110b296c')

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
  install -Dm755 target/release/roundtrip "$pkgdir/usr/bin/roundtrip"
  install -Dm644 apps/roundtrip/assets/roundtrip.desktop "$pkgdir/usr/share/applications/roundtrip.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/roundtrip/assets/icons/roundtrip-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/roundtrip.png"
  done
  install -Dm644 apps/roundtrip/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/roundtrip.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/roundtrip/assets/icons/roundtrip-256.png "$pkgdir/usr/share/pixmaps/roundtrip.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/roundtrip/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
