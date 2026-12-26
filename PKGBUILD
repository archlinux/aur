# SPDX-License-Identifier: Apache-2.0
# Maintainer: Kaz Walker <me@kazatron.com>
#
# WorkFort desktop app (Tauri + WebKitGTK) at /usr/bin/workfort, plus the
# headless service shell/proxy (scope-server) at /usr/bin/workfort-server and
# the optional sudo approval service (docs/sudo-approver.md).
pkgname=workfort
pkgver=0.102.1
pkgrel=1
pkgdesc='Desktop app for Sharkfin chat and fort services, plus the headless service shell'
arch=('x86_64' 'aarch64')
url='https://github.com/Work-Fort/Scope'
license=('Apache-2.0')
# at-spi2-core: libatk-1.0 is linked directly by src-tauri/csrc (ATK guard).
# GStreamer plugins for <video>/<audio> in WebKitGTK (webkit2gtk-4.1 only
# pulls in the GStreamer libraries, not the plugins):
#   gst-plugins-base: playbin/decodebin, typefind, appsrc/appsink, GL and
#                     converters; Ogg demux, Vorbis, Opus, Theora.
#   gst-plugins-good: MP4 demux (isomp4), WebM/Matroska demux, VP8/VP9,
#                     MP3 (mpg123, mpegaudioparse), AAC parse, autoaudiosink
#                     and PulseAudio sink.
#   gst-libav:        H.264 and AAC decoders (avdec_h264, avdec_aac).
# libayatana-appindicator: the top-bar / tray icon (StatusNotifierItem, e.g.
#   Waybar's tray). Tauri loads libayatana-appindicator3.so.1 at run time, so
#   ldd does not list it.
depends=('webkit2gtk-4.1' 'gtk3' 'libsoup3' 'glib2' 'cairo' 'pango'
         'gdk-pixbuf2' 'at-spi2-core' 'hicolor-icon-theme' 'gcc-libs' 'glibc'
         'gst-plugins-base' 'gst-plugins-good' 'gst-libav'
         'libayatana-appindicator')
optdepends=('xdg-utils: open sign-in in the default browser'
            'libnotify: desktop notification daemon client'
            'sudo: approve the root commands of agents from the desktop')
makedepends=('rust' 'cargo' 'nodejs' 'pnpm' 'pkg-config')
# makepkg's default lto option adds -flto=auto to CFLAGS: the bundled
# libsqlite3-sys objects become GCC LTO bitcode and the sqlx-macros proc-macro
# fails to dlopen ("undefined symbol: sqlite3_commit_hook").
options=('!lto')
# 0.21.0 repurposed /usr/bin/workfort (headless server -> desktop app).
install=workfort.install
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('acc61ba0805cef568729f05ef00c8c42b6ffe6d0cb99ed8d3718960bdd2f3b79')

# User tool managers (mise) put shims ahead of /usr/bin. Cargo runs rustc from
# inside git dependency checkouts (~/.cargo/git/checkouts/...), where a mise
# shim picks up the dependency's own mise config, tries to install another
# Rust and fails on untrusted config files. Build with the Arch makedepends.
_use_system_toolchain() {
    local dir path=/usr/bin
    local -a dirs
    IFS=: read -r -a dirs <<< "${PATH}"
    for dir in "${dirs[@]}"; do
        case "${dir}" in
            ''|/usr/bin|*/mise/shims|*/mise/shims/*|*/mise/installs|*/mise/installs/*) ;;
            *) path="${path}:${dir}" ;;
        esac
    done
    export PATH="${path}"
    unset RUSTC CARGO
    case "${RUSTC_WRAPPER:-}" in
        */mise/*) unset RUSTC_WRAPPER ;;
    esac
}

prepare() {
    _use_system_toolchain
    cd "Scope-${pkgver}"

    # Remove mise.toml to avoid tool version conflicts
    rm -f mise.toml

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    _use_system_toolchain
    cd "Scope-${pkgver}"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR="${PWD}/target"

    (cd web && pnpm install --frozen-lockfile)

    # Desktop app: `tauri build` runs the shell's `pnpm build`, embeds
    # web/shell/dist and enables the custom-protocol feature. SCOPE_VERSION
    # is the version Settings > About shows (the tarball has no .git).
    SCOPE_VERSION="v${pkgver}" \
        ./web/shell/node_modules/.bin/tauri build --no-bundle -- --locked

    # Headless service shell/proxy.
    cargo build --release --locked --package scope-server

    # Optional sudo approval service.
    cargo build --release --locked --package sudo-approver
}

package() {
    cd "Scope-${pkgver}"
    install -Dm755 target/release/workfort "${pkgdir}/usr/bin/workfort"
    install -Dm755 target/release/scope-server "${pkgdir}/usr/bin/workfort-server"
    install -Dm644 src-tauri/linux/workfort.desktop \
        "${pkgdir}/usr/share/applications/workfort.desktop"
    # Opt-in background service: systemctl --user enable --now workfort
    install -Dm644 src-tauri/linux/workfort.service \
        "${pkgdir}/usr/lib/systemd/user/workfort.service"
    # Opt-in root service for sudo approvals, off until an admin configures it
    # and runs: sudo workfort-sudo-approver setup
    install -Dm755 target/release/workfort-sudo-approver \
        "${pkgdir}/usr/bin/workfort-sudo-approver"
    install -Dm755 target/release/workfort-sudo-approve \
        "${pkgdir}/usr/bin/workfort-sudo-approve"
    install -Dm644 crates/sudo-approver/linux/workfort-sudo-approver.service \
        "${pkgdir}/usr/lib/systemd/system/workfort-sudo-approver.service"
    install -Dm644 crates/sudo-approver/linux/sudo-approver.example.toml \
        "${pkgdir}/usr/share/doc/${pkgname}/sudo-approver.example.toml"
    install -Dm644 docs/sudo-approver.md \
        "${pkgdir}/usr/share/doc/${pkgname}/sudo-approver.md"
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
