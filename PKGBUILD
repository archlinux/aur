# Maintainer: Kritiqual
pkgname=neovide-nightly-bin
pkgver=nightly.r1.ge91965a
pkgrel=1
pkgdesc='No Nonsense Neovim Client in Rust (nightly build)'
arch=('x86_64')
url='https://github.com/neovide/neovide'
license=('MIT')
options=('!strip')

depends=(
    'fontconfig'
    'gcc-libs'
    'glibc'
    'neovim'
)

optdepends=(
    'libxkbcommon-x11: X11 support'
)

provides=('neovide')
conflicts=('neovide')

source=(
    "neovide-linux-x86_64-${pkgver}.tar.gz::https://github.com/neovide/neovide/releases/download/nightly/neovide-linux-x86_64.tar.gz"
    'neovide.desktop::https://raw.githubusercontent.com/neovide/neovide/nightly/assets/neovide.desktop'
    'neovide.svg::https://raw.githubusercontent.com/neovide/neovide/nightly/assets/neovide.svg'
    'LICENSE::https://raw.githubusercontent.com/neovide/neovide/nightly/LICENSE'
)

sha256sums=(
    'c73f34f65416f03b0435f8a193b1959eb11a4505e41ed8846eaf983650adb086'
    '3ad74ae32262085d23541da75ead667878a9f0595ebda342e4ceb13029f80504'
    'a6870391ded090cc5f24f0cb40a8ffa67930faf109a419753ec25ac0a03177a9'
    '60c7b5e1d0b3daee2f2a504d622e47ca37f45e61bb2538a2a10e1c5555da1dd7'
)

prepare() {
    tar -xzf "neovide-linux-x86_64-${pkgver}.tar.gz"
}

check() {
    ./neovide --version
}

package() {
    install -Dm755 neovide \
        "$pkgdir/usr/bin/neovide"

    install -Dm644 neovide.desktop \
        "$pkgdir/usr/share/applications/neovide.desktop"

    install -Dm644 neovide.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/neovide.svg"

    install -Dm644 LICENSE \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
