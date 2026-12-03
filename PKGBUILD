# Maintainer: crux <crrvx@outlook.com>

pkgname=piik-bin
pkgver=2.8.2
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
sha256sums_x86_64=('126b6f4cea537f159378a08a3ff94a087af3fa6d27fc919109598bc380d07e32')
sha256sums_aarch64=('886a92c1f7def29dee43dbba70b21beef8ce0ea701334d57be84cf6b35806fac')

package() {
    install -Dm755 "$srcdir/piik-app" \
        "$pkgdir/usr/bin/piik"
}
