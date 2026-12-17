# Maintainer: Ridho Aulia' Rahman <edoaurahman@gmail.com>
pkgname=dbrust
pkgver=0.1.4
pkgrel=1
pkgdesc="Lightweight database desktop client (PostgreSQL, SQL Server, ClickHouse, Redis, MongoDB, SQLite)"
arch=('x86_64' 'aarch64')
options=('!lto')  # bundled sqlite + GCC LTO objects break lld link
url="https://github.com/edoaurahman/DbRust"
license=('MIT')
depends=('gcc-libs' 'glibc' 'openssl' 'sqlite' 'zlib' 'zstd' 'brotli'
         'libxkbcommon' 'hicolor-icon-theme')
makedepends=('cargo')
optdepends=('vulkan-icd-loader: GPU rendering via Vulkan'
            'libglvnd: GPU rendering via OpenGL'
            'wayland: Wayland session support'
            'libx11: X11 session support'
            'gnome-keyring: save passwords in the OS keyring (or KeePassXC/KWallet with Secret Service)'
            'zenity: file picker for SQLite databases'
            'kdialog: file picker for SQLite databases (KDE)')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('60ec09bfaeb02b3065347731355be26aaa507e0ffda4869ae39aa120d401059e')

prepare() {
  cd "DbRust-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "DbRust-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p dbrust
}

check() {
  cd "DbRust-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --release --workspace
}

package() {
  cd "DbRust-$pkgver"
  install -Dm755 target/release/dbrust -t "$pkgdir/usr/bin/"
  install -Dm644 packaging/dbrust.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 packaging/dbrust.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/dbrust.svg"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
