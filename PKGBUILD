# Maintainer: Simone Felici <felicisimone9@gmail.com>

pkgname=quackshell-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="A status bar inspired by ashell"
arch=('x86_64')
url="https://github.com/SimoneFelici/quackshell"
license=('MIT')
depends=('glibc' 'wayland' 'fontconfig')
optdepends=('upower: battery module'
            'pipewire-pulse: audio module')
provides=('quackshell')
conflicts=('quackshell-git')
source=("${url}/releases/download/v${pkgver}/quackshell-${pkgver}-x86_64.tar.xz"
        "LICENSE::https://raw.githubusercontent.com/SimoneFelici/quackshell/v${pkgver}/LICENSE")
sha256sums=('c5588b126a68dfc926ffe905a50243e5295f31e1c4c2453ff0d565860e9b4884'
            '9885da9160b87bf2913771e6cd36c53c50170b778202109e7abe0beb5965a0fc')

package() {
	install -Dm755 "$srcdir/quackshell" "$pkgdir/usr/bin/quackshell"
	install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
