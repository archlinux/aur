# Maintainer: Zorbatron <46525467+Zorbatron@users.noreply.github.com>

pkgname=openmeters
pkgver=1.21.1
pkgrel=1
pkgdesc="Fast and professional audio metering/visualization for Linux."

arch=("x86_64")
url="https://github.com/httpsworldview/openmeters"
license=("GPL-3.0-or-later")
depends=("pipewire" "wayland" "libxkbcommon" "vulkan-icd-loader")
makedepends=("git" "cargo" "pkgconf" "clang")
provides=("openmeters")
conflicts=("openmeters")
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=('8079f4246e9a4dfd9bba6b4a83508dc42de30582e3a75b48bd21f1902ce93060')
# force disable lto for this package; it fails linking if it's enabled
options=('!lto')

prepare() {
    cd "${srcdir}/openmeters"
    cargo fetch --locked
}

build() {
    cd "${srcdir}/openmeters"
    cargo build --frozen --release
}

check() {
    cd "${srcdir}/openmeters"
    cargo test --frozen
}

package() {
    cd "${srcdir}/openmeters"
    install -vDm755 target/release/openmeters -t "${pkgdir}/usr/bin/"
    install -vDm644 LICENSE                   -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    install -vDm644 README.md                 -t "${pkgdir}/usr/share/doc/${pkgname}/"

    cd "misc/"
    install -vDm644 openmeters.desktop        -t "${pkgdir}/usr/share/applications/"
    install -vDm644 openmeters.svg            -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"
}
