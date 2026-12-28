# Maintainer: Tuncay Eşsiz <tuncayessiz9@gmail.com>
pkgname=appimagemanager
pkgver=2.0.1
pkgrel=1
pkgdesc="Install, update, and remove AppImages on Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/tunjayoff/appimagemanager"
license=('MIT')
depends=(
    'gtk4>=4.14'
    'libadwaita>=1.5'
    'polkit'
    'desktop-file-utils'
    'gtk-update-icon-cache'
)
makedepends=(
    'cargo'
)
checkdepends=(
    'bubblewrap'
)
optdepends=(
    'fuse2: Run unextracted Type 2 AppImages via FUSE2'
    'fuse3: Alternative FUSE implementation'
    'bubblewrap: Optional per-app sandboxing'
)
# makepkg's -flto turns the bundled SQLite into GCC bitcode, which rust-lld cannot link.
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/tunjayoff/${pkgname}/archive/v${pkgver}.tar.gz")
sha256sums=('5cb8c48cd08eef8db0f77a706fcce3e52c3cfc8398ddccd9552b62119bfde409')

# Arch's own `rust` package needs no setup. With rustup, respect the active toolchain and fall back
# to stable only when there is none.
_select_toolchain() {
    if command -v rustup >/dev/null && ! rustup show active-toolchain >/dev/null 2>&1; then
        export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
    fi
}

prepare() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    _select_toolchain
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    _select_toolchain
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p aim-app

    local shell
    for shell in bash zsh fish; do
        ./target/release/appimagemanager completions "${shell}" > "target/completions.${shell}"
    done
}

check() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    _select_toolchain
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    install -Dm755 "target/release/appimagemanager" "${pkgdir}/usr/bin/appimagemanager"
    install -Dm755 "target/release/appimagemanager-helper" \
        "${pkgdir}/usr/lib/appimagemanager/appimagemanager-helper"

    install -Dm644 "data/io.github.tunjayoff.AppImageManager.desktop" \
        "${pkgdir}/usr/share/applications/io.github.tunjayoff.AppImageManager.desktop"

    install -Dm644 "data/io.github.tunjayoff.AppImageManager.metainfo.xml" \
        "${pkgdir}/usr/share/metainfo/io.github.tunjayoff.AppImageManager.metainfo.xml"

    install -Dm644 "data/io.github.tunjayoff.AppImageManager.policy" \
        "${pkgdir}/usr/share/polkit-1/actions/io.github.tunjayoff.AppImageManager.policy"

    install -Dm644 "data/icons/hicolor/256x256/apps/io.github.tunjayoff.AppImageManager.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/io.github.tunjayoff.AppImageManager.png"

    install -Dm644 "data/icons/hicolor/scalable/apps/io.github.tunjayoff.AppImageManager.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/io.github.tunjayoff.AppImageManager.svg"

    install -Dm644 "target/completions.bash" \
        "${pkgdir}/usr/share/bash-completion/completions/appimagemanager"
    install -Dm644 "target/completions.zsh" \
        "${pkgdir}/usr/share/zsh/site-functions/_appimagemanager"
    install -Dm644 "target/completions.fish" \
        "${pkgdir}/usr/share/fish/vendor_completions.d/appimagemanager.fish"

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
