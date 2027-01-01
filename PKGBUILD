# Maintainer: DolbyDAX2 <dolbydax2@fatihdurdu.xyz>
pkgname=llamatray-git
pkgver=2.0.0beta.1.r0.gb09f860
pkgrel=1
pkgdesc="Lightweight Rust multi-engine local LLM tray manager for Linux (llama.cpp, Valinor, Strata)"
arch=('x86_64' 'aarch64')
url="https://github.com/DolbyDAX2/LlamaTray"
license=('MIT')
depends=('glibc' 'gcc-libs')
makedepends=('git' 'cargo')
optdepends=(
    'vulkan-icd-loader: GPU-accelerated UI and Vulkan inference backend'
    'rocm-hip-sdk: AMD ROCm/HIP build support for llama.cpp, Valinor, and Strata'
    'cuda: NVIDIA CUDA build support'
    'polkit: graphical privilege elevation (pkexec) for installing build dependencies'
)
provides=('llamatray')
conflicts=('llamatray')
options=('!lto')
source=("${pkgname}::git+https://github.com/DolbyDAX2/LlamaTray.git")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/${pkgname}"
    git describe --long --tags --abbrev=7 2>/dev/null \
        | sed 's/^v//;s/-beta\./beta./;s/-alpha\./alpha./;s/-rc\./rc./;s/\([^-]*-g\)/r\1/;s/-/./g' \
        || printf "2.0.0beta.1.r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "${srcdir}/${pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${srcdir}/${pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "${srcdir}/${pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace
}

package() {
    cd "${srcdir}/${pkgname}"

    install -Dm755 "target/release/llamatray" "${pkgdir}/usr/bin/llamatray"
    ln -s llamatray "${pkgdir}/usr/bin/LlamaTray"

    install -Dm644 "assets/llamatray.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/llamatray.png"
    install -Dm644 "assets/llamatray.png" \
        "${pkgdir}/usr/share/pixmaps/LlamaTray.png"
    install -Dm644 "assets/llamatray-on.png" \
        "${pkgdir}/usr/share/pixmaps/LlamaTray-on.png"

    install -Dm644 "packaging/llamatray.desktop" \
        "${pkgdir}/usr/share/applications/llamatray.desktop"
    install -Dm644 "README.md" \
        "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
