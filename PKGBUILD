# Maintainer: arbitar <aur@arbi.in>
# Original Maintainer: Harrison <contact@htv04.com>
# Original Co-Maintainer: Kaleb Elwert <belak@coded.io>

pkgname=picotron
pkgver=0.3.0e
pkgrel=1
pkgdesc="A fantasy workstation for making pixelart games, animations, music, demos and other curiosities."
arch=("x86_64" "aarch64")
url="https://www.lexaloffle.com/picotron.php"
license=("custom:commercial")
depends=("sdl2")
optdepends=()
provides=("${pkgname}")

source=("${pkgname}.desktop"
        "${pkgname}.xml")
source_x86_64=("file://${pkgname}_${pkgver}_amd64.zip")
source_aarch64=("file://${pkgname}_${pkgver}_raspi.zip")

sha256sums=("04862c5d2f4ec10f4979ec316c4e14b01e073806d90bc23290e8420e142f710a"
            "45525e5ff68d3380492e188e626cf2208491ba0df79cc246aa8560e05f5b3100")
sha256sums_x86_64=("42283a7692b9bb7b7585d72a9a5204539b0498010efc1a38af3dd21a64b3a05c")
sha256sums_aarch64=("f25bd5a7b80145ca70cc18ffdf64b1606d313f6c565db255c21630e175e3f836")

package() {
  # Desktop entry
  install -Dm644 "${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
  install -Dm644 "${pkgname}.xml" "${pkgdir}/usr/share/mime/packages/${pkgname}.xml"
  install -Dm644 "picotron/lexaloffle-${pkgname}.png" "${pkgdir}/usr/share/pixmaps/${pkgname}.png"

  # License
  install -Dm644 "picotron/license.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # Binaries
  install -Dm644 "picotron/picotron.dat" "${pkgdir}/opt/${pkgname}/picotron.dat"
  install -Dm755 "picotron/picotron" "${pkgdir}/opt/${pkgname}/picotron"
  install -Dm644 "picotron/picotron_manual.txt" "${pkgdir}/opt/${pkgname}/picotron_manual.txt"

  # Pi archive doesn't have the other binary
  if [[ -f "picotron/picotron_dyn" ]]; then
    install -Dm755 "picotron/picotron_dyn" "${pkgdir}/opt/${pkgname}/picotron_dyn"
  fi

  install -d "${pkgdir}/usr/bin"
  ln -s "/opt/${pkgname}/picotron" "${pkgdir}/usr/bin/picotron"
}
