# Maintainer: secureNqwer <securenqwerty@users.noreply.github.com>
pkgname=datasynk
pkgver=0.2.0
pkgrel=1
pkgdesc='Serverless P2P file manager and network shares built in pure Rust (iroh + iced)'
arch=('x86_64' 'aarch64' 'i686' 'armv7h')
url='https://github.com/securenqwerty/datasynk'
license=('MIT' 'Apache-2.0')
depends=('gcc-libs' 'glibc' 'libxkbcommon' 'wayland' 'libx11' 'libxcb' 'vulkan-icd-loader')
makedepends=('cargo' 'pkgconf')
optdepends=('xdg-desktop-portal: native folder and file dialogs')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/securenqwerty/datasynk/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('efc3181d2eee5e1a38995003b068377f76782e55e425a45efa69bda56cd7ca7a')

prepare() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p datasynk-gui -p datasynk-cli
}

check() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --workspace
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    install -Dm755 "target/release/datasynk-gui" "${pkgdir}/usr/bin/datasynk-gui"
    install -Dm755 "target/release/datasynk-cli" "${pkgdir}/usr/bin/datasynk-cli"
    install -Dm644 "assets/datasynk.desktop" "${pkgdir}/usr/share/applications/datasynk.desktop"
    install -Dm644 "assets/datasynk.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/datasynk.png"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 "LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
    install -Dm644 "LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
