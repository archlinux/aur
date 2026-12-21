# Maintainer: Jai Brown (AUR: JaINTP) <dev [at] jaintp [dot] com>

# openbnet has no tagged releases yet (status: "Early" upstream), so this is
# packaged as a VCS (-git) package tracking the default branch.
#
# Upstream's documented build is `cargo build --release --workspace`, which
# produces four native Linux binaries: openbattlenet (the launcher),
# openbnet-webview (GTK4/WebKitGTK sign-in window), openbnet-webpane (WPE
# WebKit shop pages) and openbnet-voice (voice chat helper). A fifth
# workspace member, openbnet-gamelogin, is a Windows-only helper that has to
# be cross-compiled separately and is not built or packaged here; without
# it, games still start but show their own Battle.net login screen inside
# Wine.
#
# This PKGBUILD builds those four packages explicitly with -p instead of
# --workspace, skipping the Windows-only openbnet-gamelogin stub and the
# xkbcommon-sys shim crate that --workspace would otherwise also build.
#
# options=('!lto') is required: with makepkg's lto build option on, the
# -flto makepkg adds to CFLAGS makes GCC emit LTO-only object code for
# aws-lc-sys's C sources, which rust-lld (the linker cargo/rustc invokes for
# the final binary) cannot consume; the result is aws-lc-sys's whole API
# (used by rustls, via tungstenite's rustls-tls-webpki-roots feature in
# openbnet-account) coming up as undefined symbols at the final link of
# openbattlenet. CARGO_PROFILE_RELEASE_LTO=off (Cargo's own, separate LTO
# setting, from the workspace's [profile.release]) is kept alongside it as a
# second, independently-confirmed-safe guard.
#
# openbnet is an independent interoperability project; it is not affiliated
# with or endorsed by Blizzard Entertainment.

pkgname=openbnet-git
pkgver=r99.ecba604
pkgrel=1
pkgdesc="Open-source game launcher for Battle.net titles on Linux"
arch=('x86_64')
url="https://github.com/GloriousEggroll/openbnet"
license=('GPL-3.0-or-later')
options=('!lto')
depends=(
    'gtk4'
    'webkitgtk-6.0'
    'wpewebkit'
    'libsoup3'
    'libxkbcommon'
    'hicolor-icon-theme'
)
makedepends=(
    'rust'
    'git'
    'pkgconf'
)
optdepends=(
    'umu-launcher: use the system umu-run instead of the bundled copy'
    'proton-ge-custom: recommended Proton build for running games'
)
provides=('openbnet')
conflicts=('openbnet')
source=("$pkgname::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "$pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "$pkgname"

    export CARGO_TARGET_DIR="${srcdir}/target"
    # aws-lc-sys (pulled in by tungstenite's rustls-tls-webpki-roots feature)
    # fails to link under thin LTO: rust-lld reports its versioned symbols
    # (aws_lc_<ver>_*) as undefined. Disabling LTO for this build avoids it;
    # the env var overrides the workspace's [profile.release] lto = "thin".
    export CARGO_PROFILE_RELEASE_LTO=off
    cargo build --release --locked \
        -p openbnet \
        -p openbnet-webview \
        -p openbnet-webpane \
        -p openbnet-voice
}

package() {
    cd "$pkgname"

    install -Dm755 "${srcdir}/target/release/openbattlenet" \
        "${pkgdir}/usr/bin/openbattlenet"
    install -Dm755 "${srcdir}/target/release/openbnet-webview" \
        "${pkgdir}/usr/bin/openbnet-webview"
    install -Dm755 "${srcdir}/target/release/openbnet-webpane" \
        "${pkgdir}/usr/bin/openbnet-webpane"
    install -Dm755 "${srcdir}/target/release/openbnet-voice" \
        "${pkgdir}/usr/bin/openbnet-voice"

    install -Dm644 crates/openbnet/assets/openbattlenet.desktop \
        "${pkgdir}/usr/share/applications/openbattlenet.desktop"
    install -Dm644 crates/openbnet/assets/openbattlenet.svg \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/openbattlenet.svg"

    install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
    install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
