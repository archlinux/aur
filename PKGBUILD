# Maintainer: crux <crrvx@outlook.com>

pkgname=piik-bin
pkgver=2.9.0
pkgrel=1
pkgdesc="a free, open-source screen sharing tool"
arch=('x86_64' 'aarch64')
url="https://piik.tv"
license=('MIT')
depends=()
makedepends=()
optdepends=()
provides=('piik')
conflicts=('piik' 'piik-git')
options=()
source_x86_64=("piik-${pkgver}-x64.tar.gz::https://github.com/TNTcraftHIM/Piik/releases/download/v${pkgver}/piik-app-linux-amd64.zip")
source_aarch64=("piik-${pkgver}-aarch64.tar.gz::https://github.com/TNTcraftHIM/Piik/releases/download/v${pkgver}/piik-app-linux-arm64.zip")
sha256sums_x86_64=('17e3fabf85ddf84b96f7aab0e4f388954ffcc5177f02bb5c04643f5edcec8595')
sha256sums_aarch64=('3088e4c8bda1c6d3fa3fc3a83e10e111fccdb76e50861a8e2bc1d9cea9a8703f')

package() {
    install -Dm755 "$srcdir/piik-app" \
        "$pkgdir/usr/bin/piik"
}
