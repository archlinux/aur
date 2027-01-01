# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=nym-wallet
pkgver=1.2.24
pkgrel=1
pkgdesc='The next generation of privacy infrastructure (Nym Wallet)'
arch=('x86_64')
url='https://nym.com/'
license=('Apache-2.0' 'GPL-3.0-only' 'MIT')
depends=(
    'cairo'
    'dbus'
    'gdk-pixbuf2'
    'glib2'
    'glibc'
    'gtk3'
    'libgcc'
    'libsoup3'
    'openssl'
    'webkit2gtk-4.1'
)
makedepends=('cargo' 'git' 'nodejs' 'pnpm')
options=('!lto')
# NOTE: Build scripts read metadata from git, so use the repo instead of a release tarball.
source=("git+https://github.com/nymtech/nym.git#tag=nym-wallet-v$pkgver"
        'NymWallet.desktop')
sha512sums=('bf6370ecb041fc33add9ba7db911aec04067ad323a9f022856999c5625fc0c49ab5b55ae94786c16b17c30f58d2c194b26f7299bdf4124c4e10f669b0984b292'
            'f8f7f6db8965130616f99aff1341626abcb58a5c300531042be15f90edb96d0ac53c1467fbd829928698ef8a98564dd4b4295e3baeadee219ae750a13e127346')

_setenv() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR="$srcdir/target"
    # About 1000 crates are fetched, tolerate slow or stalling connections to crates.io.
    export CARGO_NET_RETRY=10
    export CARGO_HTTP_MULTIPLEXING=false
    # Use the system pnpm instead of downloading the version pinned in package.json.
    export pnpm_config_pm_on_fail=ignore
    export pnpm_config_store_dir="$srcdir/pnpm-store"
    # Dependencies are installed in prepare(), don't reinstall them on `pnpm run`.
    export pnpm_config_verify_deps_before_run=false
}

prepare() {
    _setenv
    cd nym

    pnpm install --frozen-lockfile --filter '@nymproject/nym-wallet-app...'

    cd nym-wallet
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    _setenv
    cd nym

    # Workspace packages the wallet frontend depends on.
    pnpm --filter '@nymproject/nym-wallet-app^...' run build

    cd nym-wallet
    pnpm run webpack:prod
    # The frontend gets embedded into the binary, so Tauri bundler is not needed.
    cargo build --frozen --release --package NymWallet
}

package() {
    install -Dm755 target/release/NymWallet -t "$pkgdir/usr/bin/"
    install -Dm644 NymWallet.desktop -t "$pkgdir/usr/share/applications/"

    cd nym
    local icons=nym-wallet/src-tauri/icons
    local hicolor="$pkgdir/usr/share/icons/hicolor"
    install -Dm644 $icons/32x32.png "$hicolor/32x32/apps/NymWallet.png"
    install -Dm644 $icons/64x64.png "$hicolor/64x64/apps/NymWallet.png"
    install -Dm644 $icons/128x128.png "$hicolor/128x128/apps/NymWallet.png"
    install -Dm644 $icons/128x128@2x.png "$hicolor/256x256/apps/NymWallet.png"
    install -Dm644 $icons/icon.png "$hicolor/512x512/apps/NymWallet.png"

    install -Dm644 LICENSES/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
