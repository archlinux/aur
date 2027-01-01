# Maintainer: Selene0623 <24740306+Selene0623@users.noreply.github.com>

_pkgname=IrateGoose
pkgname=irate_goose-bin
pkgver=1.3.0
pkgrel=3
pkgdesc="GUI to configure virtual surround sound capabilities of PipeWire (prebuilt release binary)"
arch=('x86_64')
url="https://github.com/Barafu/IrateGoose"
license=('MIT')
depends=('pipewire' 'libdbus' 'xdg-desktop-portal' 'gtk3' 'libx11' 'libxcb')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip')
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
source_x86_64=("${pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/irate_goose")
sha256sums=('5bdd5cf8fdb9cfd52e029d141c17d502cf1ebf4085e7197250572b9952451b5a')
sha256sums_x86_64=('7b2b9e26e88133a2bbd2b295157dcd86d5e94572564192bec4ed5a730769cc77')

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}" \
    "${pkgdir}/usr/bin/irate_goose"

  local _src="${srcdir}/${_pkgname}-${pkgver}"

  install -dm755 "${pkgdir}/usr/share/applications"
  sed -e "s|{EXEC}|/usr/bin/irate_goose|g" \
      -e "s|{VERSION}|${pkgver}|g" \
      -e "s|^Icon=.*|Icon=irate_goose|g" \
    "${_src}/data/barafu-irategoose.desktop.template" \
    > "${pkgdir}/usr/share/applications/irate_goose.desktop"

  install -Dm644 "${_src}/data/dev.barafu_albino.irate-goose.appdata.xml" \
    "${pkgdir}/usr/share/metainfo/dev.barafu_albino.irate-goose.appdata.xml"

  install -Dm644 "${_src}/data/IrateGoose256.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/irate_goose.png"

  install -Dm644 "${_src}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
