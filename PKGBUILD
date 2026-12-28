# Maintainer: Kaarel <github.com/kaareloun>
# Builds nib from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-nib
_app=nib
pkgver=0.1.0
pkgrel=1
pkgdesc="A fast modal editor for the terminal: Vim keys, language servers, git and a file tree with no plugins to set up"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'ripgrep')
optdepends=('git: change marks, blame, diffs and the git graph'
            'wl-clipboard: share the clipboard on Wayland'
            'xclip: share the clipboard on X11'
            'ttf-geist-mono-nerd: file icons, any Nerd Font works')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('b14c0f9e7ec424062127baef3984083e401a338aa685f1f6959efc67389722f3')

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
