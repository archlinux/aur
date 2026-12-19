# Maintainer: TheAssFoundation <https://github.com/TheAssFoundation>
pkgname=asscode
pkgver=1.0.13
pkgrel=1
pkgdesc="Coding-agent workspace for Claude, Codex and Ollama with sandboxed tools and optional desktop commands"
arch=('x86_64')
url="https://github.com/TheAssFoundation/asscode"
license=('GPL-3.0-or-later')
# bubblewrap (the sandbox) and git (.git protection checks, job reviews) are run, not linked: namcap cannot see them.
depends=('gtk4' 'glib2' 'graphene' 'sqlite' 'libgcc' 'glibc' 'bash' 'bubblewrap' 'git' 'hicolor-icon-theme'
         'python')
makedepends=('cargo' 'gcc')
optdepends=('claude-code: Claude models on your Claude plan (the claude command)'
            'openai-codex: OpenAI models on your ChatGPT plan (the codex command)'
            'ollama: local models'
            'github-cli: GitHub sign-in, clone, push and pull requests'
            'espeak-ng: speech when a model tells you something'
            'plasma-workspace: the Usage Meter widget (local.usagemeter) for the panel or desktop')
install=asscode.install
# Pin the reviewed source independently of moving branches and release tags.
_commit=50dec8aef6ba9b9b649a94dd0be2265afa68bbe5
source=("$pkgname-$_commit.tar.gz::https://codeload.github.com/TheAssFoundation/asscode/tar.gz/$_commit")
sha256sums=('2a59108d939a20959578e4cd68b513450378d8259c94efdd96b857ac63ba695e')
options=('!lto')

prepare() {
    cd "$pkgname-$_commit"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

_build_env() {
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
}

build() {
    cd "$pkgname-$_commit"
    _build_env
    cargo build --frozen --release -p asscode-cli -p asscode-app
}

check() {
    cd "$pkgname-$_commit"
    _build_env
    test "$(target/release/asscode-desktop --version)" = "AssCode $pkgver-$pkgrel"
    test "$(target/release/asscode --version | python -c 'import json,sys; print(json.load(sys.stdin)["version"])')" = "$pkgver-$pkgrel"
    python -B -m unittest discover -s usage-meter/tests
    # The parts that need no sandbox, display or model: policy, store and provider logic.
    cargo test --frozen --release -p asscode-policy -p asscode-store -p asscode-providers
    cargo test --frozen --release -p asscode-core --lib chat::attachment::tests
    cargo test --frozen --release -p asscode-app layout::sidebar_visibility_survives_restart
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
    install -Dm644 usage-meter/README.md "$pkgdir/usr/share/doc/asscode/usage-meter/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/asscode/LICENSE"
}
