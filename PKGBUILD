# Maintainer: TheAssFoundation <https://github.com/TheAssFoundation>
pkgname=asscode
pkgver=1.0.3
pkgrel=1
pkgdesc="Coding-agent workspace: Claude, Codex and Ollama work through governed, sandboxed tools in your folders"
arch=('x86_64')
url="https://github.com/TheAssFoundation/asscode"
license=('GPL-3.0-or-later')
# bubblewrap (the sandbox) and git (.git protection checks, job reviews) are run, not linked: namcap cannot see them.
depends=('gtk4' 'glib2' 'graphene' 'wayland' 'sqlite' 'libgcc' 'glibc' 'bash' 'bubblewrap' 'git' 'hicolor-icon-theme')
makedepends=('cargo')
optdepends=('ollama: local models'
            'python: web search for models (SearXNG, installed per user)')
install=asscode.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('85df45fe8d72ad14fd7a53403be379e67b7dada9122780cd540284340ba8b054')
options=('!lto')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo build --frozen --release -p asscode-cli -p asscode-app
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    # The parts that need no sandbox, display or model: policy, store and provider logic.
    cargo test --frozen --release -p asscode-policy -p asscode-store -p asscode-providers
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/asscode "$pkgdir/usr/bin/asscode"
    install -Dm755 target/release/asscode-desktop "$pkgdir/usr/bin/asscode-desktop"
    install -Dm644 crates/asscode-app/assets/asscode.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/org.asscode.Desktop.svg"
    install -Dm644 packaging/org.asscode.Desktop.desktop "$pkgdir/usr/share/applications/org.asscode.Desktop.desktop"
    install -Dm755 scripts/install-web-search.sh "$pkgdir/usr/share/asscode/install-web-search.sh"
    install -Dm644 README.md "$pkgdir/usr/share/doc/asscode/README.md"
    cp -r docs "$pkgdir/usr/share/doc/asscode/docs"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/asscode/LICENSE"
}
