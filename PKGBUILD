# Maintainer: silvertuanzi <126318157+silvertuanzi@users.noreply.github.com>

pkgname="kohaku-terrarium-bin"
_pkgname="kohaku-terrarium"
pkgver=2.2.7
pkgrel=1

provides=("${_pkgname}")
conflicts=("${_pkgname}")

pkgdesc='Universal agent framework desktop app'
arch=("x86_64" "aarch64")
url="https://github.com/Kohaku-Lab/KohakuTerrarium"

license=('LicenseRef-KohakuTerrarium')

source=("LICENSE-KohakuTerrarium")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::https://github.com/Kohaku-Lab/KohakuTerrarium/releases/download/v${pkgver}/KohakuTerrarium_${pkgver}_amd64.deb")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.deb::https://github.com/Kohaku-Lab/KohakuTerrarium/releases/download/v${pkgver}/KohakuTerrarium_${pkgver}_arm64.deb")
sha256sums=('SKIP')
sha256sums_x86_64=('8f37c613209af2fe4ae16bb5cc184bc349d4b9e5df6b4a1ab9022cfec4ce9d45')
sha256sums_aarch64=('9a5871f74ffd8f64f6ee7441d1d2b2a2abe4c6abeabadd36227aef70b410f8be')
options=(!strip !debug)

package() {
    depends=('libayatana-appindicator' 'webkit2gtk-4.1' 'gtk3')
    bsdtar -xf data.tar.gz -C "$pkgdir/"
    install -Dm644 LICENSE-KohakuTerrarium "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
    # upstream deb ships icon in nonstandard 937x937 dir that hicolor index.theme ignores
    install -Dm644 "$pkgdir/usr/share/icons/hicolor/937x937/apps/kohakuterrarium.png" \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/kohakuterrarium.png"
    rm -rf "$pkgdir/usr/share/icons/hicolor/937x937"
}
