# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Co-maintainer: krishnassh <krishna.pytech@gmail.com>
#
# pkgver and the checksums are rewritten by the release workflow; .SRCINFO is
# generated at publish time, so it is not kept in this repository.
_gitauthor=KrishnaSSH
_appname=gophertube
pkgname=${_appname}-bin
pkgver=3.0.2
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
sha256sums_x86_64=('a2539e9047c4396082b39443dc1e6cc11d2d444cf803729886afef6eb9336e7f')
sha256sums_i686=('e346652010e7dcc72b242c71b4fb71a5120b8c6ea2b74bf82c5300799ea60d96')
sha256sums_aarch64=('5dbbca216933131ad58a31f94bebc18cb9c7ef483836fbb79389c18ac5e903d6')
sha256sums_armv7h=('5ca1c92b980e75de219749937a7522dfc7d843b027aabdb5702ba01667567288')

package() {
  install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"
  install -Dm644 "${_appname}-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"
  install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
