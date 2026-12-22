# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Co-maintainer: krishnassh <krishna.pytech@gmail.com>
#
# pkgver and the checksums are rewritten by the release workflow; .SRCINFO is
# generated at publish time, so it is not kept in this repository.
_gitauthor=KrishnaSSH
_appname=gophertube
pkgname=${_appname}-bin
pkgver=3.0.3
pkgrel=1
pkgdesc="Minimal terminal YouTube client (prebuilt binary)"
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
url="https://github.com/${_gitauthor}/${_appname}"
license=('GPL-3.0-only')
depends=('fzf' 'chafa' 'mpv' 'yt-dlp')
optdepends=('ffmpeg: merge video and audio when downloading')
provides=("${_appname}")
conflicts=("${_appname}")
options=('!strip')

_ghraw="https://raw.githubusercontent.com/${_gitauthor}/${_appname}/v${pkgver}"
_ghrel="${url}/releases/download/v${pkgver}/${_appname}"

source=("README-${pkgver}.md::${_ghraw}/README.md"
        "LICENSE-${pkgver}::${_ghraw}/LICENSE"
        "${_appname}-${pkgver}.1::${_ghraw}/man/gophertube.1")
source_x86_64=("${_appname}-x86_64-${pkgver}::${_ghrel}-linux-amd64-v${pkgver}")
source_i686=("${_appname}-i686-${pkgver}::${_ghrel}-linux-386-v${pkgver}")
source_aarch64=("${_appname}-aarch64-${pkgver}::${_ghrel}-linux-arm64-v${pkgver}")
source_armv7h=("${_appname}-armv7h-${pkgver}::${_ghrel}-linux-arm-v${pkgver}")

sha256sums=('1d4a478d1162be44e3c10270dc9a37620ff743343fed889509f40b4e93b9d6f8'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            'aaf86769b9761653d39bad7bda25995d1adb1cc40db3d92fef7b273dff98a1b3')
sha256sums_x86_64=('1fbfad1d0243334b3c349282edbeaa01bce31479c81ca3099f7385b0e5f42320')
sha256sums_i686=('15aa1d3269b26d27ff020aae447052ddba4ecb2fdfa2943be573907ca296dce0')
sha256sums_aarch64=('8406eddd568fa8e2f209981486360feeb8c335fd7eb801ac6245ee11edd74fb7')
sha256sums_armv7h=('5a4a38a99903469490b90a345197ff3176aadd86bd7b2fd3481153799091ed01')

package() {
  install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"
  install -Dm644 "${_appname}-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"
  install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
