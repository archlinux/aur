# Maintainer: Fei_xiangShi <admin at fxs dot life>

pkgname=fy1sync-bin
_pkgname=fy1sync
pkgver=0.9.1
pkgrel=2
pkgdesc="Electron desktop app for aligned esports video, commentary and danmaku"
arch=('x86_64' 'aarch64')
url="https://github.com/Fy1ng/Fy1Sync"
license=('GPL-3.0-or-later')
depends=('alsa-lib' 'at-spi2-core' 'gtk3' 'libnotify' 'libsecret' 'libxss' 'libxtst'
         'mesa' 'nss' 'gnutls' 'xdg-utils' 'hicolor-icon-theme')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}.desktop"
        "${_pkgname}-${pkgver}-icon.png::https://raw.githubusercontent.com/Fy1ng/Fy1Sync/v${pkgver}/packaging/icon-source.png"
        "${_pkgname}-${pkgver}-icon-256.png::https://raw.githubusercontent.com/Fy1ng/Fy1Sync/v${pkgver}/packaging/icon.png")
source_x86_64=("Fy1Sync-${pkgver}-linux-x64.tar.gz::${url}/releases/download/v${pkgver}/Fy1Sync-${pkgver}-linux-x64.tar.gz")
source_aarch64=("Fy1Sync-${pkgver}-linux-arm64.tar.gz::${url}/releases/download/v${pkgver}/Fy1Sync-${pkgver}-linux-arm64.tar.gz")
sha256sums=('79aa060fe6e4137b3fd6bffd300ccd33190093b1eee41ffc81bc2f5ca285b0d3'
            'dca65c26256c7e898554a354051c8cfca6d2bd68b16232ae5b8af67c3c30a252'
            'ce1d302b990742bbadb451b0f0050eeee659bdfa883d40a65188a88da4d7be2a')
sha256sums_x86_64=('9bb1d763d45f25c5fdc7f1e5380fa71c1ca42995f5916eb5d990d4a1a3f49b6c')
sha256sums_aarch64=('e41fecf799693e44d5e7975da192a9b17f2964e6a8123960ef42065f92415478')

package() {
  local _arch
  case "${CARCH}" in
    x86_64)  _arch=x64 ;;
    aarch64) _arch=arm64 ;;
  esac

  install -dm755 "${pkgdir}/opt/${_pkgname}"
  cp -a "${srcdir}/Fy1Sync-${pkgver}-linux-${_arch}/." "${pkgdir}/opt/${_pkgname}/"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${_pkgname}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 "${srcdir}/${_pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  # hicolor has no 1024x1024 directory; use upstream's 256px icon there and keep the 1024px source as pixmaps fallback
  install -Dm644 "${srcdir}/${_pkgname}-${pkgver}-icon-256.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"
  install -Dm644 "${srcdir}/${_pkgname}-${pkgver}-icon.png" \
    "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"

  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/opt/${_pkgname}/resources/tools/licenses/Fy1Sync-LICENSE.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  ln -s "/opt/${_pkgname}/resources/tools/licenses/THIRD-PARTY-NOTICES.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.md"
}
