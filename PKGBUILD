# Maintainer: tsndr <mail@tobias-schneider.io>
pkgname=dbased
pkgver=0.3.4
pkgrel=1
pkgdesc="Clean Libadwaita GUI Database Client for MySQL and PostgreSQL"
arch=('x86_64' 'aarch64')
url="https://github.com/tsndr/dbased"
license=('MIT')
depends=(
    'gcc-libs'
    'glib2'
    'glibc'
    'gtk4'
    'gtksourceview5'
    'hicolor-icon-theme'
    'libadwaita'
    'pango'
)
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c47625cee3ee841b74e70b056e8d15501697d2d714195710a19319dd60e0f190')

prepare() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
    sed -i "0,/^version = \".*\"/s//version = \"${pkgver}\"/" Cargo.toml
    sed -i '/^name = "dbased"$/{n;s/^version = ".*"/version = "'"${pkgver}"'"/}' Cargo.lock
}

build() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "${pkgname}-${pkgver}"
    make PREFIX=/usr DESTDIR="$pkgdir" install-files
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
