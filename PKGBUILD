# Maintainer: Avenge Media <avengemediallc at gmail dot com>
_pkgauthor=duxlabs-dev
_repo=dux-edit
_binname=dux-edit
_alias=dedit
_appid=dev.duxlabs.edit

pkgname=dux-edit-bin
pkgver=0.2.4
pkgrel=2
pkgdesc="Text and document editor for Wayland from Dux Labs (prebuilt binary)"
arch=('x86_64' 'aarch64')
_barch=('amd64' 'arm64')
url="https://github.com/${_pkgauthor}/${_repo}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_repo}/v${pkgver}"
_urlrel="${url}/releases/download/v${pkgver}"
license=('MIT')
depends=('libdux-qt-runtime.so' 'qt6-declarative')
optdepends=('hunspell: spellcheck'
            'hunspell-en_us: English spellcheck dictionary'
            'polkit: save root-owned files')
provides=("${_repo}=${pkgver}" "${_alias}")
conflicts=("${_repo}" "${_alias}" 'dux-edit-git')

source=(
  "LICENSE-${pkgver}::${_urlraw}/LICENSE"
  "README-${pkgver}.md::${_urlraw}/README.md"
  "${_appid}-${pkgver}.desktop::${_urlraw}/assets/${_appid}.desktop"
  "${_appid}-${pkgver}.metainfo.xml::${_urlraw}/assets/${_appid}.metainfo.xml"
  "${_appid}-${pkgver}.policy::${_urlraw}/assets/${_appid}.policy"
  "${_appid}-${pkgver}.svg::${_urlrel}/${_appid}.svg"
  "${_binname}-completions-${pkgver}.tar.gz::${_urlrel}/${_binname}-completions-${pkgver}.tar.gz"
)
source_x86_64=("${_binname}-${arch[0]}-${pkgver}.gz::${_urlrel}/${_binname}-linux-${_barch[0]}.gz")
source_aarch64=("${_binname}-${arch[1]}-${pkgver}.gz::${_urlrel}/${_binname}-linux-${_barch[1]}.gz")

# Filled by updpkgsums once v0.1.0 is released
sha256sums=('0c4c01a73eb7d2d1286a7e60e580dd53b605636dc46a57c9c3318e8e23efc676'
            '1f8becf6d998c2b43846fbab4dcdc550c55cc9fbfd934406865830aef95e0de7'
            'bac44d3986d987393225e2208c14f2c00397bd006afe70f0e918d1891835e9c3'
            '4d12bc19b3b98206d7a7499aec09603eac1de09728be76f24cd31d4fe3ff22bb'
            '4784c4ed156953f5ec108af110f20391c3ad39e5e46d566bb27de8dcac615e4c'
            '53a1d1b7c5cafc5aecf02ca2f1943aa398e5dba0634757bce832c87500fa9580'
            '2fa5f7a842a55cec56c0ff724d5351a82d55438b11df6cee8480c640bdbc4bfa')
sha256sums_x86_64=('f9677bfc5de646231fdfad18e733457e929810a4a616edbc36de245da1c66837')
sha256sums_aarch64=('cc4d874c79d6297c9679028181951f8037cd77c29b11c760e34496eee5d6281d')

# makepkg's mime sniffing does not reliably detect a gzipped ELF, so decompress it ourselves
noextract=("${_binname}-${arch[0]}-${pkgver}.gz" "${_binname}-${arch[1]}-${pkgver}.gz")

prepare() {
  cd "${srcdir}" || exit 1

  gzip -dcf "${_binname}-${CARCH}-${pkgver}.gz" > "${_binname}-${CARCH}-${pkgver}"
}

package() {
  cd "${srcdir}" || exit 1

  install -Dm755 "${_binname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_binname}"
  ln -s "${_binname}" "${pkgdir}/usr/bin/${_alias}"

  install -Dm644 "${_binname}"      "${pkgdir}/usr/share/bash-completion/completions/${_binname}"
  install -Dm644 "_${_binname}"     "${pkgdir}/usr/share/zsh/site-functions/_${_binname}"
  install -Dm644 "${_binname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_binname}.fish"

  install -Dm644 "${_appid}-${pkgver}.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_appid}.svg"
  install -Dm644 "${_appid}-${pkgver}.desktop" \
    "${pkgdir}/usr/share/applications/${_appid}.desktop"
  install -Dm644 "${_appid}-${pkgver}.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/${_appid}.metainfo.xml"
  install -Dm644 "${_appid}-${pkgver}.policy" \
    "${pkgdir}/usr/share/polkit-1/actions/${_appid}.policy"

  install -Dm644 "LICENSE-${pkgver}"   "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
