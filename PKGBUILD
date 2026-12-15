# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Co-maintainer: krishnassh <krishna.pytech@gmail.com>
#
# pkgver and the checksums are rewritten by the release workflow; .SRCINFO is
# generated at publish time, so it is not kept in this repository.
_gitauthor=KrishnaSSH
_appname=gophertube
pkgname=${_appname}-bin
pkgver=3.0.0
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

sha256sums=('7a02b0bf94d17a34519746d980cf903dd54e7ac2c30d6d4d3a47cb3b971f5169'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            'c899cda2d20e3dfc5ec88c94ee4d96ce60712e1e98015ae1655693035dd6a7df')
sha256sums_x86_64=('6add7d6474d69afdf48acb5181a833815f2ca3001a8394756a167a83616b43cb')
sha256sums_i686=('25459f7c3936b3285767e57b6139274d54d617703ab937e7741d7e4c8904b489')
sha256sums_aarch64=('e75f678130709321d4c6965043cfe018c24eecaba06abffafedf8138f21d5350')
sha256sums_armv7h=('4f40693a33c92274814267bfe091999ff01045cd76084446a81e659f45397a7e')

package() {
  install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"
  install -Dm644 "${_appname}-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"
  install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
