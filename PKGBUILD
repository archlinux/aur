# Maintainer: Kieran Moy <kfatyuip@gmail.com>

_pkgname=termgram
pkgname=termgram-bin
pkgver=0.1.52
pkgrel=1
pkgdesc="A lightweight, keyboard-first Telegram client for the terminal (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/iebb/termgram"
license=('MIT')
optdepends=('xdg-utils: open files and links')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/iebb/termgram/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/iebb/termgram/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/iebb/termgram/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-aarch64.tar.gz")
sha256sums=('ae6268319b7ceffb025f8792dda0381d0e07a6614aab0354098ceb60c3cb8ae5')
sha256sums_x86_64=('e31a2de1490e9ecf2d9be55eb160877742d6b66724ccc4b1e7f5c49dad6eef83')
sha256sums_aarch64=('3ad7f3bf54c50cb63283da40d19964ecfbb8543ec8936cbe4daa66113eaf7f48')

package() {
    # The upstream Linux release is a static musl build; the tarball
    # contains only the tg executable.
    install -Dm755 tg -t "${pkgdir}/usr/bin"
    install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
