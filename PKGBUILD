# Maintainer: Konstantin Rannev <konstantin d0t rannev @t secria d0t me>

pkgname=secria-vpn-bin
pkgver=2.2.0
pkgrel=1
pkgdesc="Native client with WireGuard and the post-quantum preshared key"
arch=('x86_64' 'aarch64')
url="https://secria.me"
license=('LicenseRef-SecriaTerms')
depends=('wireguard-tools' 'nftables' 'iproute2' 'hicolor-icon-theme')
provides=("${pkgname%-bin}=$pkgver")
conflicts=("${pkgname%-bin}")
options=('!debug' '!strip')

source=("LICENSE")
sha256sums=('1174513f1c18025d404892e9cd72744b574ea8844857351ecad7e043aca55cb9')

source_x86_64=("${pkgname}-${pkgver}-x86_64.pkg.tar.zst::https://secria.me/download/linux/${pkgname%-bin}-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('68a40a071f9adaeeb1b592a84c3427b7a4970678ab4bc25b0ae18dd49c130d4f')

source_aarch64=("${pkgname}-${pkgver}-aarch64.pkg.tar.zst::https://secria.me/download/linux/${pkgname%-bin}-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('961565bb95a524ab57a42015929f5a1ee26016a856f300d3acac4d3d26cf9d7f')

package() {
    cd "$srcdir"

    # .pkg.tar.zst files are automatically unpacked into $srcdir by makepkg
    cp -rv usr "$pkgdir/"    

    # Install the Terms of Service as the license
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
