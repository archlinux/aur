# Maintainer: Phusit Somboonyingsuk <lazykern@gmail.com>

pkgname=mprisence-bin
_pkgname=${pkgname%-bin}
pkgver=v1.10.2
pkgrel=1
pkgdesc="Discord Rich Presence for MPRIS media players"
arch=("x86_64")
url="https://github.com/lazykern/mprisence"
license=("MIT")
depends=("dbus" "libgcc" "libstdc++" "ca-certificates")
provides=("mprisence")
install=mprisence-bin.install
_filename="$_pkgname-$pkgver-$CARCH-unknown-linux-gnu.tar.gz"
source=("$url/releases/download/$pkgver/$_filename"
        "mprisence-bin.install"
        "mprisence.service"
        "LICENSE")
sha256sums=('d4d310713c86e2b824e17401d316826899696645c7001113d1497bdc895b5e8b'
            '1e22f693b00c2d0f744375c0b517c25172e783f6ab8d48160472983a81bb5fe2'
            '636da738dc9ee5769fdf24a7ded3e196338ca7819d1e2c69571b79151b5446ee'
            'd7fa7468ebf10e9bf9938159b17e603a264cc948c339995cfcb47dd34cad5162')

package() {
    cd "$srcdir"
    install -Dm755 "mprisence" "$pkgdir/usr/bin/mprisence"
    install -Dm644 "mprisence.service" "$pkgdir/usr/lib/systemd/user/mprisence.service"
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
