# Maintainer: Goldbro233 <bowensun_06@outlook.com>
# SPDX-License-Identifier: 0BSD

pkgname=hillstone-scc-cli
pkgver=5.7.1.12488
_cli_ver=0.1.1
pkgrel=2
_upstream_url='https://images.hillstonenet.com/uploads/20260130/202601301535170117/o_HillstoneSecureConnect_5.7.1.12488_ff64cf12.run'
pkgdesc='Headless Hillstone Secure Connect VPN core service (GUI stripped) with Rust IPC CLI'
arch=('x86_64')
url='https://github.com/GoldBro233/hillstone-scc-cli'
license=('MIT' 'LicenseRef-Hillstone-Proprietary')
depends=('glibc' 'libgcc')
optdepends=(
    'gnome-keyring: Secret Service backend for user credentials'
    'kwallet: alternative Secret Service backend for user credentials'
)
makedepends=('7zip' 'python' 'rust')
options=('!strip' '!debug' '!lto')
install=hillstone-scc-cli.install
source=(
    "$pkgname-$_cli_ver.tar.gz::$url/archive/refs/tags/v$_cli_ver.tar.gz"
    'extract-hillstone-core.py'
    'hillstone-scc.service'
)
source_x86_64=("HillstoneSecureConnect-$pkgver.run::$_upstream_url")
noextract=("HillstoneSecureConnect-$pkgver.run")
sha256sums=('0d72b3e29a1197678dc1c4d78274ccafa60d50ff5f80d09a362ca167a7a09e86'
            '4958415fde9e937c3080c2260e6fb922612e88992e07232559801586fcd3b10e'
            '6618fdab42f77e44c3c7807e6bc51e3abbad5fa183d197ac64880b56b5422de9')
sha256sums_x86_64=('08211634f204fed9ba94c033ad5a1334dc51773cbd4d52cf66d07cde7cbce0dc')

prepare() {
    python3 "$srcdir/extract-hillstone-core.py" \
        "$srcdir/HillstoneSecureConnect-$pkgver.run" \
        "$srcdir/hillstone-core"

    test -f "$srcdir/hillstone-core/bin/HillstoneSecureConnectService"
    test ! -e "$srcdir/hillstone-core/bin/HillstoneSecureConnect"

    cd "$srcdir/$pkgname-$_cli_ver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$srcdir/$pkgname-$_cli_ver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$srcdir/$pkgname-$_cli_ver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    install -Dm755 "$srcdir/$pkgname-$_cli_ver/target/release/hillstone-scc-cli" \
        "$pkgdir/usr/bin/hillstone-scc-cli"
    install -Dm755 "$srcdir/hillstone-core/bin/HillstoneSecureConnectService" \
        "$pkgdir/usr/lib/$pkgname/HillstoneSecureConnectService"

    install -dm755 "$pkgdir/usr/share/$pkgname/resources"
    cp -a "$srcdir/hillstone-core/resources/." "$pkgdir/usr/share/$pkgname/resources/"
    find "$pkgdir/usr/share/$pkgname/resources" -type d -exec chmod 755 {} +
    find "$pkgdir/usr/share/$pkgname/resources" -type f -exec chmod 644 {} +

    install -Dm644 "$srcdir/hillstone-scc.service" \
        "$pkgdir/usr/lib/systemd/system/hillstone-scc.service"
    install -Dm644 "$srcdir/$pkgname-$_cli_ver/config.example.toml" \
        "$pkgdir/usr/share/doc/$pkgname/config.example.toml"
    install -Dm644 "$srcdir/$pkgname-$_cli_ver/README.md" \
        "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "$srcdir/$pkgname-$_cli_ver/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/hillstone-core/LICENSE-Hillstone" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE-Hillstone"
}
