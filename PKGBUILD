# Maintainer: Neal Peng<vimlinux@proton.me>

pkgname=govault
pkgver=0.10.1
pkgrel=1
pkgdesc="Native zero-CGO desktop client for Vaultwarden and Bitwarden-compatible servers"
arch=('x86_64')
url="https://github.com/txchen/govault"
license=('MIT')
depends=('glibc')
provides=('govault')
conflicts=('govault-bin')
options=('!strip')
source=(
    "govault-${pkgver}-linux-x64.pkg.tar.gz::${url}/releases/download/v${pkgver}/govault-${pkgver}-linux-x64.pkg.tar.gz"
    "govault-LICENSE::https://raw.githubusercontent.com/txchen/govault/v${pkgver}/LICENSE"
)
sha256sums=('2d14672c7ed1c3ea0ab01b3fa3fd330299837e9097ce9483d8a6af41f7a3e77f'
    'SKIP')
package() {
    bsdtar -xzf "govault-${pkgver}-linux-x64.pkg.tar.gz" -C "$pkgdir" opt usr
    install -Dm644 govault-LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
