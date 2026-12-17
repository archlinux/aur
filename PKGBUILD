# Maintainer: TheAssFoundation <https://github.com/TheAssFoundation>
pkgname=asscode
pkgver=1.0.7
pkgrel=5
pkgdesc="Coding-agent workspace for Claude, Codex and Ollama with sandboxed tools and optional desktop commands"
arch=('x86_64')
url="https://github.com/TheAssFoundation/asscode"
license=('GPL-3.0-or-later' 'GPL-3.0-only' 'AGPL-3.0-or-later' 'MIT')
# bubblewrap (the sandbox) and git (.git protection checks, job reviews) are run, not linked: namcap cannot see them.
depends=('gtk4' 'glib2' 'graphene' 'sqlite' 'libgcc' 'libstdc++' 'glibc' 'bash' 'bubblewrap' 'git' 'hicolor-icon-theme'
         'python' 'vulkan-icd-loader')
makedepends=('cargo' 'vulkan-headers' 'shaderc' 'gcc')
optdepends=('claude-code: Claude models on your Claude plan (the claude command)'
            'openai-codex: OpenAI models on your ChatGPT plan (the codex command)'
            'ollama: local models'
            'github-cli: GitHub sign-in, clone, push and pull requests'
            'espeak-ng: speech when a model tells you something'
            'vulkan-driver: hardware Vulkan 1.3 rendering for Mineral Glass materials'
            'plasma-workspace: the Usage Meter widget (local.usagemeter) for the panel or desktop')
install=asscode.install
# Pin the reviewed source independently of moving branches and release tags.
_commit=5ed4ca84193b47f3bbde373ccfb0d8322cf1db53
source=("$pkgname-$_commit.tar.gz::https://codeload.github.com/TheAssFoundation/asscode/tar.gz/$_commit")
sha256sums=('6cd2d8562454df72df2d2f3f1e102c26ba9063bbb5b205f831eedd64fd9d8659')
options=('!lto')

prepare() {
    cd "$pkgname-$_commit"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

_build_env() {
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    export ASSCODE_PACKAGE_VERSION="$pkgver-$pkgrel"
    # QuickJS embeds __FILE__ from Cargo's absolute build directory in its assertions.
    export CFLAGS="$CFLAGS -fmacro-prefix-map=$srcdir=."
}

build() {
    cd "$pkgname-$_commit"
    _build_env
    cargo build --frozen --release -p asscode-cli -p asscode-app
}

check() {
    cd "$pkgname-$_commit"
    _build_env
    # The parts that need no sandbox, display or model: policy, store and provider logic.
    cargo test --frozen --release -p asscode-policy -p asscode-store -p asscode-providers
    cargo test --frozen --release -p asscode-app theme::stylesheet_tests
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
    cp -r crates/asscode-app/assets/mineral "$pkgdir/usr/share/licenses/asscode/"
    chmod -R u=rwX,go=rX "$pkgdir/usr/share/licenses/asscode/mineral"
}
