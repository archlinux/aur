# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Co-maintainer: krishnassh <krishna.pytech@gmail.com>
#
# pkgver and the checksums are rewritten by the release workflow; .SRCINFO is
# generated at publish time, so it is not kept in this repository.
_gitauthor=KrishnaSSH
_appname=gophertube
pkgname=${_appname}-bin
pkgver=3.0.1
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

sha256sums=('c083521991e4c986393413a5786c9389a6406fba6e96d7b7de8941c2b183a705'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            'c899cda2d20e3dfc5ec88c94ee4d96ce60712e1e98015ae1655693035dd6a7df')
sha256sums_x86_64=('20190a4a2f1f14f9ec35eb3b9004bbc9596c5cef5bd40b4859b307e2ad3daa9f')
sha256sums_i686=('1e82254cc00b2461fa2a7c2cec4f35a8cfc23066e5e622fc96cebfe839f3b842')
sha256sums_aarch64=('a5193d1a163be5746663d886561f5fc88868e7f948da8da01815ebf9e41689db')
sha256sums_armv7h=('0187ca639222c81ba9ad64caa2e7cbb62302487a9502b3206697cb34dd1d3808')

package() {
  install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"
  install -Dm644 "${_appname}-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"
  install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
