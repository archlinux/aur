# Maintainer: John Mylchreest <jmylchreest@gmail.com>
pkgname=recursh-git
pkgver=0.0.1
pkgrel=1
pkgdesc='Local encrypted shell history with Indicis search (Git main)'
arch=('x86_64' 'aarch64')
url='https://github.com/jmylchreest/recursh'
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=('zsh: interactive history integration' 'keyutils: passphrase session cache' 'org.freedesktop.secrets: automatic key storage')
makedepends=('cargo' 'git')
provides=("recursh=$pkgver")
conflicts=('recursh' 'recursh-bin')
source=("recursh::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/recursh"
    local version
    version=$(awk -F'"' '/^version = "/ {print $2; exit}' Cargo.toml)
    printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/recursh"
    CARGO_NET_GIT_FETCH_WITH_CLI=true cargo fetch --locked
}

build() {
    cd "$srcdir/recursh"
    cargo build --frozen --release --bin recursh
}

check() {
    cd "$srcdir/recursh"
    cargo test --frozen --release --workspace
}

package() {
    cd "$srcdir/recursh"
    install -Dm755 target/release/recursh "$pkgdir/usr/bin/recursh"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/recursh/README.md"
}
