# SPDX-License-Identifier: Apache-2.0
# Maintainer: Kaz Walker <me@kazatron.com>
#
# WorkFort desktop app (Tauri + WebKitGTK) at /usr/bin/workfort, plus the
# headless service shell/proxy (scope-server) at /usr/bin/workfort-server.
pkgname=workfort
pkgver=0.21.1
pkgrel=1
pkgdesc='Desktop app for Sharkfin chat and fort services, plus the headless service shell'
arch=('x86_64' 'aarch64')
url='https://github.com/Work-Fort/Scope'
license=('Apache-2.0')
# at-spi2-core: libatk-1.0 is linked directly by src-tauri/csrc (ATK guard).
depends=('webkit2gtk-4.1' 'gtk3' 'libsoup3' 'glib2' 'cairo' 'pango'
         'gdk-pixbuf2' 'at-spi2-core' 'hicolor-icon-theme' 'gcc-libs' 'glibc')
optdepends=('xdg-utils: open sign-in in the default browser'
            'libnotify: desktop notification daemon client')
makedepends=('rust' 'cargo' 'nodejs' 'pnpm' 'pkg-config')
# makepkg's default lto option adds -flto=auto to CFLAGS: the bundled
# libsqlite3-sys objects become GCC LTO bitcode and the sqlx-macros proc-macro
# fails to dlopen ("undefined symbol: sqlite3_commit_hook").
options=('!lto')
# 0.21.0 repurposed /usr/bin/workfort (headless server -> desktop app).
install=workfort.install
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6d41cecea1b6c48fa0ccc8bc12fed373781bfc24bdf259ec17ac1af41f5f550f')

prepare() {
    cd "Scope-${pkgver}"

    # Remove mise.toml to avoid tool version conflicts
    rm -f mise.toml

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "Scope-${pkgver}"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR="${PWD}/target"

    (cd web && pnpm install --frozen-lockfile)

    # Desktop app: `tauri build` runs the shell's `pnpm build`, embeds
    # web/shell/dist and enables the custom-protocol feature.
    ./web/shell/node_modules/.bin/tauri build --no-bundle -- --locked

    # Headless service shell/proxy.
    cargo build --release --locked --package scope-server
}

package() {
    cd "Scope-${pkgver}"
    install -Dm755 target/release/workfort "${pkgdir}/usr/bin/workfort"
    install -Dm755 target/release/scope-server "${pkgdir}/usr/bin/workfort-server"
    install -Dm644 src-tauri/linux/workfort.desktop \
        "${pkgdir}/usr/share/applications/workfort.desktop"
    local size src
    for size in 32 64 128 256 512; do
        case "${size}" in
            256) src=src-tauri/icons/128x128@2x.png ;;
            512) src=src-tauri/icons/icon.png ;;
            *)   src="src-tauri/icons/${size}x${size}.png" ;;
        esac
        install -Dm644 "${src}" \
            "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/workfort.png"
    done
    install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
