# Maintainer: Lotte V
# Contributor: Lotte V
pkgname=ultrakiss
pkgver=5.5
pkgrel=1
pkgdesc="Full featured IDE for creating, editing and viewing online KiSS sets"
arch=('any')
url="https://github.com/kisekae/UltraKiss"
license=('GPL-3.0')
groups=('ultrakiss')
depends=('java-runtime=17' 'hicolor-icon-theme' 'jre17-openjdk')
makedepends=('java-environment=17')
source=("$pkgname-$pkgver.sh::https://github.com/kisekae/${pkgname}/releases/download/V${pkgver}/${pkgname}_unix_${pkgver//./_}.sh"
		"ultrakiss.desktop")
md5sums=('7ca82b61f01dfc7ef6b9c979940ed8d4'
         '486a3c20a3cba0e344a0f794d7afea94')
sha256sums=('0a2fcdde5d4b257ff7596b189f6e3d8ed8e7f68bfd7e7b50e4cc90481d4cce7a'
            'a7850eda7f44532e3446dbf01c20b4d98b63ce6bd5e3cfefa00113438774d45a')

package() {
    export HOME="${srcdir}"
    mkdir -p "${srcdir}/.javaprefs"

    sh "${srcdir}/${pkgname}-${pkgver}.sh" -q \
        -dir "${pkgdir}/opt/${pkgname}" \
        -destination "${pkgdir}/opt/${pkgname}" \
        -Vinstall4j.createDesktopSymbol=false \
        -Vinstall4j.createMenuEntries=false \
        -J-Djava.util.prefs.userRoot="${srcdir}/.javaprefs" \
        -J-Djava.util.prefs.systemRoot="${srcdir}/.javaprefs" \
        -overwrite

    install -dm644 "${pkgdir}/usr/bin"
    ln -s "/opt/${pkgname}/UltraKiss_${pkgver}" "${pkgdir}/usr/bin/${pkgname}"

    cd /opt/${pkgname}
    find . -type d -exec chmod 0755 {} \;
    find . -type f -exec chmod 0777 {} \;

    install -Dm644 "${pkgdir}/opt/${pkgname}/.install4j/UltraKiss_${pkgver}.png" "${pkgdir}/usr/share/pixmaps/${pkgname}.png"

    install -Dm644 "${srcdir}/${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
}

