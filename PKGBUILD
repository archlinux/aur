# Maintainer: Avenge Media <avengemediallc at gmail dot com>
_pkgauthor=duxlabs-dev
_repo=dux-edit
_binname=dedit
_appid=dev.duxlabs.edit

pkgname=dux-edit-bin
pkgver=2.2.2
pkgrel=1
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
provides=("${_repo}=${pkgver}" "${_binname}")
conflicts=("${_repo}" "${_binname}" 'dux-edit-git')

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
            '8c4f97da1fea09e9da564b22f7e1164797d1de56acc1e9cb1c786f67bf402516'
            'e92ec96587bffa23367b15545141b66babe1384e11e04bed0ffbff983f0edfdd'
            'f78bec0e01d1c8de81984d5179889cc339967125748f65cf54c3c8d90c7dcb54'
            'bcbe1cdf6784bedce0b8d0ea2e9f0c1fe54ebc63079677fbb760b93d5c760ffe'
            '53a1d1b7c5cafc5aecf02ca2f1943aa398e5dba0634757bce832c87500fa9580'
            '4bf123e96bd2880c32788411166f5d2579fa122d707f0157067ad8a39e697ea0')
sha256sums_x86_64=('ac12172ba39f1454872817a2d68257231f735d40275b8ff8f4b3458d50ce45b1')
sha256sums_aarch64=('bdf3b3b9b254ffe32c51f2ff1a5be95be5a0745d463ca26fc92bb07593e3c5a4')

# makepkg's mime sniffing does not reliably detect a gzipped ELF, so decompress it ourselves
noextract=("${_binname}-${arch[0]}-${pkgver}.gz" "${_binname}-${arch[1]}-${pkgver}.gz")

prepare() {
  cd "${srcdir}" || exit 1

  gzip -dcf "${_binname}-${CARCH}-${pkgver}.gz" > "${_binname}-${CARCH}-${pkgver}"
}

package() {
  cd "${srcdir}" || exit 1

  install -Dm755 "${_binname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_binname}"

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
