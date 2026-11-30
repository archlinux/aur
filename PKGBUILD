# Maintainer: Benny <zuiden@ilorentz.org>
pkgname=0security
pkgver=0.47.0
pkgrel=1
pkgdesc='Persistent AI security agents that find and fix security risks (includes foxguard)'
arch=('x86_64' 'aarch64')
url='https://github.com/0sec-labs/0security'
license=('MIT OR Apache-2.0')
depends=('gcc-libs' 'glibc')
makedepends=('git' 'cargo' 'nodejs' 'pnpm' 'bun>=1.3.14' 'python')
provides=('foxguard')
conflicts=('foxguard' '0security-bin')
# Bun-compiled executables carry their bundle after the ELF payload; stripping corrupts them.
options=('!strip' '!debug' '!lto')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

prepare() {
    cd "$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"

    # pnpm honours the repo's packageManager pin (pnpm 9) and fetches it itself.
    export PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 CI=1
    pnpm install --frozen-lockfile --store-dir "$srcdir/pnpm-store"
}

build() {
    cd "$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p foxguard

    export PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 CI=1
    pnpm --filter "@0/cli..." build
    pnpm --filter "@0/web..." build

    # Same compile step as upstream releases, minus their telemetry keys (left
    # unset, so none are embedded). Compile for the native target so Bun uses
    # its own runtime instead of downloading the baseline one.
    local _target
    case "$CARCH" in
        x86_64)  _target=bun-linux-x64 ;;
        aarch64) _target=bun-linux-arm64 ;;
    esac
    ZERO_BUILD_RELEASE_CHANNEL=beta \
        bash scripts/bun-compile.sh "$_target" dist-bin/0security
}

check() {
    cd "$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release -p foxguard
    test "$(dist-bin/0security --version)" = "$pkgver"
}

package() {
    cd "$pkgname"
    install -Dm755 dist-bin/0security                   "$pkgdir/usr/bin/0security"
    ln -s 0security                                     "$pkgdir/usr/bin/0"
    install -Dm755 target/release/foxguard              "$pkgdir/usr/bin/foxguard"
    install -Dm755 target/release/foxguard-mcp          "$pkgdir/usr/bin/foxguard-mcp"
    install -Dm755 target/release/foxguard-adapter      "$pkgdir/usr/bin/foxguard-adapter"
    install -Dm644 LICENSE-MIT                          "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
    install -Dm644 LICENSE-APACHE                       "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
    install -Dm644 README.md                            "$pkgdir/usr/share/doc/$pkgname/README.md"
}
