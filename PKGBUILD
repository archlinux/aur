# Maintainer: Zadkiel AHARONIAN <hello@zadkiel.fr>
# Repository: https://github.com/aslafy-z/aur-packages

# No `# renovate:` annotation: upstream publishes no app release, and pkgver()
# derives the version from the checkout at build time.
#
# Built from feat/tauri3-qt, the branch of Streamline-HQ/streamline-player#12:
# the desktop app on Tauri 3 with Qt and QtWebEngine on Linux, where main still
# runs on WebKitGTK. Switch the source to main once that pull request merges.
pkgname=streamline-player-git
_pkgname=streamline-player
_branch=feat/tauri3-qt
pkgver=0.1.0.r334.g9dfcf72
pkgrel=1
pkgdesc='Desktop player for a Streamline media library (Qt and QtWebEngine build)'
arch=('x86_64' 'aarch64')
url='https://github.com/Streamline-HQ/streamline-player'
license=('GPL-3.0-only')
depends=(
    'glibc'
    'hicolor-icon-theme'
    'libgcc'
    'libstdc++'
    'mpv'
    'qt6-base'
    'qt6-webchannel'
    'qt6-webengine'
)
makedepends=('cargo' 'git' 'nodejs' 'pnpm' 'pkgconf')
optdepends=('qt6-wayland: native Wayland windows')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
# makepkg's -flto leaves GCC LTO objects in aws-lc-sys's static library, which
# rust-lld cannot read, and the link fails on undefined aws_lc symbols.
options=('!lto')
source=(
    "${_pkgname}::git+${url}.git#branch=${_branch}"
    "${_pkgname}.desktop"
)
sha256sums=('SKIP'
            '75f9ff4fbdb61212d639b09c7cef901d219f2dd87eae391d485e6fe8adf84b16')

pkgver() {
    cd "${srcdir}/${_pkgname}"

    local _version
    _version=$(sed -n 's/^version = "\(.*\)"/\1/p' src-tauri/Cargo.toml)
    printf '%s.r%s.g%s' "${_version}" \
        "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "${srcdir}/${_pkgname}"

    # rust-toolchain.toml pins a release plus Android and Windows targets that
    # rustup would download; the host's stable toolchain builds the app.
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"

    pnpm install --frozen-lockfile --store-dir "${srcdir}/pnpm-store"
}

build() {
    cd "${srcdir}/${_pkgname}"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target

    # What `cargo tauri build` does without bundling: the UI first, then the
    # app with tauri/custom-protocol, which serves the UI embedded in the
    # binary instead of loading the dev server. TAURI_ENV_PLATFORM, which the
    # Tauri CLI would set, selects the native UI; without it Vite builds the
    # web player, which takes its own origin (localhost) as the server.
    TAURI_ENV_PLATFORM=linux pnpm build
    cargo build --frozen --release -p streamline-player \
        --features tauri/custom-protocol
}

package() {
    cd "${srcdir}/${_pkgname}"

    install -D -m755 target/release/streamline-player \
        "${pkgdir}/usr/bin/streamline-player"
    # Named after the app ID (tauri.conf.json identifier): the desktop portal
    # and Wayland compositors match the window to its entry by that name.
    install -D -m644 "${srcdir}/${_pkgname}.desktop" \
        "${pkgdir}/usr/share/applications/com.datahearth.streamline-player.desktop"

    local _size
    for _size in 32 64 128; do
        install -D -m644 "src-tauri/icons/${_size}x${_size}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/${_pkgname}.png"
    done
    install -D -m644 src-tauri/icons/128x128@2x.png \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"

    install -D -m644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
