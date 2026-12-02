# Maintainer: Cheek <81954613+milkyicedtea at users dot noreply dot github dot com>
# Published to the AUR by .github/workflows/aur.yml. The in-tree
# packaging/arch/PKGBUILD builds from the local checkout instead.
pkgname=scampi
pkgver=0.1.2
pkgrel=1
pkgdesc="SSH/SFTP/RDP connection manager with a native Qt UI and Rust core"
arch=('x86_64')
url="https://github.com/milkyicedtea/scampi"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-svg' 'dbus' 'glibc' 'hicolor-icon-theme')
makedepends=('cmake' 'ninja' 'cargo' 'rust' 'pkgconf' 'qcoro')
# Rust's bundled SQLite is C compiled with makepkg's -flto; rustc links with lld,
# which cannot read GCC LTO objects ("undefined symbol: sqlite3_*").
options=('!lto')
optdepends=(
    'freerdp: RDP sessions (xfreerdp)'
    'tmux: persistent remote terminal sessions'
    'bitwarden-cli: Bitwarden synchronization'
    'tailscale: Tailscale network status'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('03f3b41e7d004c66c50a3f3f618301a73fbb0eaf082e206c09d4410db9c30aec')

prepare() {
    export CARGO_HOME="$srcdir/cargo-home"
    cd "$pkgname-$pkgver"
    cargo fetch --locked
}

build() {
    export CARGO_HOME="$srcdir/cargo-home"
    cmake -S "$pkgname-$pkgver" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DSCAMPI_RUST_RELEASE=ON \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build --target scampi
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}

# vim: set ft=sh:
