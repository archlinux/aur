# Maintainer: marcool04

pkgname=magnolia-qda
_name=Magnolia
_name_lc=magnolia
pkgver=2.4.2
pkgrel=1
pkgdesc="Free and open-source qualitative data analysis software."
arch=('x86_64')
url="https://github.com/caledavis/$_name"
license=('EUPL-1.2')
depends=(
    cairo
    dbus
    gdk-pixbuf2
    glib2
    glibc
    gtk3
    libgcc
    libsoup3
    webkit2gtk-4.1
    xdg-utils
)
makedepends=(
    npm
    cargo-tauri
)
source=(
  "${pkgname}-${pkgver}.zip::${url}/archive/refs/tags/v${pkgver}.zip"
  "${pkgname}.desktop"
)
sha256sums=('e906189d02fd2a3a098d4e24d2b8b2879dfe484710877f64f881c51e5ca16a9d'
            'ae872917b09c435709d674cf1b66deff859cad2b8401240acdc1af2218917137')
options=('!lto')

build() {
    cd "${srcdir}/${_name}-$pkgver"
    npm ci
    cargo-tauri build --no-bundle
}

package() {
    cd "${srcdir}"
    install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications/"
    cd "${srcdir}/${_name}-$pkgver"
    install -Dm644 "LICENSE" \
            "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "./magnoliaicon.png" \
            "${pkgdir}/usr/share/icons/${pkgname}/${pkgname}.png"
    install -dm755 "${pkgdir}/var/log/$pkgname"
    install -Dm755 "target/release/$_name_lc" "${pkgdir}/usr/bin/$pkgname"
}
