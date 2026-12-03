# Maintainer: robertfoster
# Contributor: said
# Contributor: Ner0
# Contributor: farnsworth517

pkgname=soulseekqt
pkgver=20260430 # renovate: datasource=github-tags depName=M0Rf30/soulseekqt-binaries
_pkgver=2026-4-30
_appimage="SoulseekQt-${_pkgver}-wayland.AppImage"
pkgrel=1
pkgdesc="A desktop client for the Soulseek peer-to-peer file sharing network"
arch=('x86_64')
url="https://www.slsknet.org/news/"
license=('CUSTOM')
depends=('freetype2')

source=(
  "https://github.com/M0Rf30/soulseekqt-binaries/releases/download/${pkgver}/${_appimage}.tgz"
  "https://github.com/M0Rf30/soulseekqt-binaries/raw/main/desktop/${pkgname}.desktop"
  "https://github.com/M0Rf30/soulseekqt-binaries/raw/main/desktop/${pkgname}.png"
  "https://github.com/M0Rf30/soulseekqt-binaries/raw/main/desktop/${pkgname}.sh"
)
options=("!strip")

prepare() {
  cd "$srcdir"
  msg2 "Extraction..."
  chmod +x "${_appimage}"
  ./"${_appimage}" --appimage-extract
}

package() {
  cd "$srcdir"

  mkdir -p "${pkgdir}/opt/"
  cp -r squashfs-root "${pkgdir}/opt/$pkgname"

  # launcher script expects the binary at the AppDir root
  ln -s usr/bin/SoulseekQt "${pkgdir}/opt/$pkgname/SoulseekQt"

  # Desktop resources
  install -Dm755 "${pkgname}.sh" \
    "${pkgdir}/usr/bin/$pkgname"
  install -Dm644 "${pkgname}.png" \
    "${pkgdir}/usr/share/pixmaps/soulseek.png"
  install -Dm644 "$pkgname.desktop" \
    "${pkgdir}/usr/share/applications/$pkgname.desktop"

  msg2 "Cleanup"

  chmod 755 -R "${pkgdir}/opt/$pkgname"

  # This fix context menu on right click in search results
  rm -rf "${pkgdir}"/opt/soulseekqt/{AppRun,.DirIcon,default.desktop,default.png,*.AppImage}
}

sha256sums=('f3914de8a638a1b9e122462cc7555dc2f509e1abeb2e0ce147b8433e7445b7f8'
  'ecb2e829138c9d8373b5ba4e042e01ef34b3701ddc306f753acf894fff4047bf'
  '5097f36ea49f1a61cbb975507de99dc7e768d0377e3736b431fee47f13a45e1c'
  '8d74a05712838f5250496d7538e8354a716e2ec4138a8bc9948886a85ef1c9cb')
