# Maintainer: Kaarel <github.com/kaareloun>
# Builds burrow from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-burrow
_app=burrow
pkgver=0.10.1
pkgrel=1
pkgdesc="A fast, keyboard-friendly file browser for Linux, with previews and a trash"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'xdg-utils')
optdepends=('glib2: move files on other drives to their trash'
            'libarchive: extract rar, iso, deb and rpm files (bsdtar)'
            'gvfs: network shares and phones in the sidebar'
            'gvfs-mtp: Android phones'
            'gvfs-smb: Windows and NAS shares')
makedepends=('cargo')
conflicts=('burrow')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('ff8186d43338267a08f445d4ab08f329ee2e31dfef671ddda71f111522c43c44')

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
  install -Dm755 target/release/burrow "$pkgdir/usr/bin/burrow"
  install -Dm644 apps/burrow/assets/burrow.desktop "$pkgdir/usr/share/applications/burrow.desktop"
  install -Dm644 apps/burrow/assets/burrow.shortcuts "$pkgdir/usr/share/beacon/shortcuts/burrow.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/burrow/assets/icons/burrow-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/burrow.png"
  done
  install -Dm644 apps/burrow/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/burrow.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/burrow/assets/icons/burrow-256.png "$pkgdir/usr/share/pixmaps/burrow.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/burrow/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
