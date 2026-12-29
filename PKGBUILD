# Maintainer: Kaarel <github.com/kaareloun>
# Builds nib from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-nib
_app=nib
pkgver=0.2.3
pkgrel=1
pkgdesc="A minimal code editor with Vim keys, made to review the code your AI agent writes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'ripgrep')
optdepends=('git: change marks, blame, diffs and the git graph'
            'wl-clipboard: share the clipboard on Wayland'
            'xclip: share the clipboard on X11')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('1f43821f41166869f33f95f91440d1d61d8602cec774aa758351ab4af2eba66e')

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
  install -Dm755 target/release/nib "$pkgdir/usr/bin/nib"
  install -Dm644 apps/nib/assets/nib.desktop "$pkgdir/usr/share/applications/nib.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/nib/assets/icons/nib-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/nib.png"
  done
  install -Dm644 apps/nib/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/nib.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/nib/assets/icons/nib-256.png "$pkgdir/usr/share/pixmaps/nib.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/nib/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
