# Maintainer: raprism <ra.prism@gmail.com>

pkgname=saturnus-app
_reponame=saturnus
pkgver=0.13.0
pkgrel=1
pkgdesc='Emulator of HP calculators (48SX/GX, 49G, 38G-40G, 42S, 28S, ...) with file transfer, desktop app'
arch=('x86_64')
url='https://github.com/ractive/saturnus'
license=('MIT')
depends=('cairo' 'curl' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme'
         'libgcc' 'libsoup3' 'webkit2gtk-4.1' 'xdg-utils')
makedepends=('binaryen' 'cargo' 'lld' 'nodejs' 'rust-wasm' 'wasm-bindgen' 'wasm-pack')
source=("${_reponame}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('37d076282f30e212e95cee733591c3c73666d9dc411d751889f1ffa08d2b8839')

prepare() {
    cd "${_reponame}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked
}

build() {
    cd "${_reponame}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target

    # The page's wasm. makepkg's flags are for the host CPU, not for wasm32.
    env -u RUSTFLAGS -u CFLAGS -u CXXFLAGS -u LDFLAGS \
        CARGO_TARGET_DIR="${PWD}/target" sh web/build.sh -- --locked

    # custom-protocol is what "cargo tauri build" sets: it embeds the page
    cargo build --frozen --release -p saturnus-tauri --features tauri/custom-protocol
}

package() {
    cd "${_reponame}-${pkgver}"
    install -Dm755 "target/release/${pkgname}" -t "${pkgdir}/usr/bin/"

    local _icons=crates/saturnus-tauri/icons _hicolor="${pkgdir}/usr/share/icons/hicolor"
    install -Dm644 "${_icons}/32x32.png" "${_hicolor}/32x32/apps/${pkgname}.png"
    install -Dm644 "${_icons}/128x128.png" "${_hicolor}/128x128/apps/${pkgname}.png"
    install -Dm644 "${_icons}/128x128@2x.png" "${_hicolor}/256x256/apps/${pkgname}.png"

    # as in upstream's .deb (crates/saturnus-tauri/linux/saturnus.desktop)
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/${pkgname}.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=Saturnus
Comment=Emulator of HP calculators with file transfer
Exec=${pkgname}
Icon=${pkgname}
StartupWMClass=${pkgname}
Terminal=false
Categories=Education;
DESKTOP

    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
