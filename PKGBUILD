# Maintainer: Dmytro Meleshko <qzlgeb.zryrfuxb@tznvy.pbz(rot13)>
_pkgname=mindustry-server
pkgname=${_pkgname}-bin
pkgver=160.9
pkgrel=1
epoch=2
pkgdesc="Server of a sandbox tower defense game written in Java"
arch=("x86_64")
url="https://github.com/Anuken/Mindustry"
license=("GPL3")
depends=("java-runtime>=8" "sh" "hicolor-icon-theme")
makedepends=("libicns")
provides=(${_pkgname})
conflicts=(${_pkgname})
source=("${pkgname}-${pkgver}.jar::https://github.com/Anuken/Mindustry/releases/download/v${pkgver}/server-release.jar"
        "${pkgname}.sh"
        "${pkgname}.desktop")
sha256sums=('426719062d280a3c5cef02a203ea37d708b829873ea8055877932e10a651839d'
            '679727847ba70773cee4f902114345e095b27f425aa00c4d3860d247705ed1f0'
            '053030932334f40145e927f6c7e9ebf01bd28ddd1e7b9fba6234b51cc83ad241')
noextract=("${pkgname}-${pkgver}.jar")

build() {
  bsdtar -xOf "${pkgname}-${pkgver}.jar" icons/icon.icns > "${pkgname}.icns"
  icns2png --extract "${pkgname}.icns"
}

package() {
  install -Dm755 "${pkgname}.sh" "${pkgdir}/usr/bin/${_pkgname}"
  local icon_size; for icon_size in 256 512 1024; do
    install -Dm644 "${pkgname}_${icon_size}x${icon_size}x32.png" \
      "${pkgdir}/usr/share/icons/hicolor/${icon_size}x${icon_size}/apps/${_pkgname}.png"
  done
  install -Dm644 "${pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm755 "${pkgname}-${pkgver}.jar" "${pkgdir}/usr/share/java/${_pkgname}/server-release.jar"
}
