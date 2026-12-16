# Maintainer: TheAssFoundation <https://github.com/TheAssFoundation>
pkgname=asscode
pkgver=1.0.7
pkgrel=1
pkgdesc="Coding-agent workspace: Claude, Codex and Ollama work through governed, sandboxed tools in your folders"
arch=('x86_64')
url="https://github.com/TheAssFoundation/asscode"
license=('GPL-3.0-or-later')
# bubblewrap (the sandbox) and git (.git protection checks, job reviews) are run, not linked: namcap cannot see them.
depends=('gtk4' 'glib2' 'graphene' 'wayland' 'sqlite' 'libgcc' 'glibc' 'bash' 'bubblewrap' 'git' 'hicolor-icon-theme'
         'python')
makedepends=('cargo')
optdepends=('claude-code: Claude models on your Claude plan (the claude command)'
            'openai-codex: OpenAI models on your ChatGPT plan (the codex command)'
            'ollama: local models'
            'github-cli: GitHub sign-in, clone, push and pull requests'
            'espeak-ng: speech when a model tells you something'
            'plasma-workspace: the Usage Meter widget (local.usagemeter) for the panel or desktop')
install=asscode.install
# Pin the reviewed source independently of moving branches and release tags.
_commit=211a64fefc66bfe8727ddf7bc1d3ab3bbbdefe68
source=("$pkgname-$_commit.tar.gz::https://codeload.github.com/TheAssFoundation/asscode/tar.gz/$_commit")
sha256sums=('dfc63a1fe44960713565d7d6afede752035a48d2325ef6a428c97f698deb205b')
options=('!lto')

prepare() {
    cd "$pkgname-$_commit"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$_commit"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo build --frozen --release -p asscode-cli -p asscode-app
}

check() {
    cd "$pkgname-$_commit"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    # The parts that need no sandbox, display or model: policy, store and provider logic.
    cargo test --frozen --release -p asscode-policy -p asscode-store -p asscode-providers
}

package() {
    cd "$pkgname-$_commit"
    install -Dm755 target/release/asscode "$pkgdir/usr/bin/asscode"
    install -Dm755 target/release/asscode-desktop "$pkgdir/usr/bin/asscode-desktop"
    install -Dm644 crates/asscode-app/assets/asscode.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/org.asscode.Desktop.svg"
    install -Dm644 packaging/org.asscode.Desktop.desktop "$pkgdir/usr/share/applications/org.asscode.Desktop.desktop"
    install -Dm755 scripts/install-web-search.sh "$pkgdir/usr/share/asscode/install-web-search.sh"
    # The Usage Meter: Plasma widget plus its helper, run at login as a user service with plan limits on.
    install -dm755 "$pkgdir/usr/share/plasma/plasmoids"
    cp -r usage-meter/package "$pkgdir/usr/share/plasma/plasmoids/local.usagemeter"
    chmod -R u=rwX,go=rX "$pkgdir/usr/share/plasma/plasmoids/local.usagemeter"
    install -Dm644 packaging/asscode-usage-meter.service "$pkgdir/usr/lib/systemd/user/asscode-usage-meter.service"
    install -Dm644 README.md "$pkgdir/usr/share/doc/asscode/README.md"
    cp -r docs "$pkgdir/usr/share/doc/asscode/docs"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/asscode/LICENSE"
}
