# Maintainer: Simone Felici <felicisimone9@gmail.com>

pkgname=quackshell-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="An ashell-inspired status bar"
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
sha256sums=('0f6e0085e1a9e0080b3271a0918e5bb372b8b82ff7d046065a7f78a4cf02f25e'
            '9885da9160b87bf2913771e6cd36c53c50170b778202109e7abe0beb5965a0fc')

package() {
	install -Dm755 "$srcdir/quackshell" "$pkgdir/usr/bin/quackshell"
	install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
