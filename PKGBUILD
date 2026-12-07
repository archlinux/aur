# Maintainer: Mark Collins <tera_1225 hat hotmail ðot com>

pkgname=magnolia-qda
_name=Magnolia
_name_lc=magnolia
pkgver=2.4.0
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
sha256sums=('0bae550dc76a1d06afe292dd06eba2575b13051bbddcecf419aa439d50b8f958'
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
