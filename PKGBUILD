# Maintainer: Phusit Somboonyingsuk <lazykern@gmail.com>

pkgname=mprisence-bin
_pkgname=${pkgname%-bin}
pkgver=v1.12.2
pkgrel=1
pkgdesc="Discord Rich Presence for MPRIS media players"
arch=("x86_64")
url="https://github.com/lazykern/mprisence"
license=("MIT")
depends=("dbus" "libgcc" "libstdc++" "ca-certificates")
provides=("mprisence=${pkgver#v}")
conflicts=("mprisence")
install=mprisence-bin.install
_filename="$_pkgname-$pkgver-$CARCH-unknown-linux-gnu.tar.gz"
source=("$url/releases/download/$pkgver/$_filename"
        "mprisence-bin.install"
        "mprisence.service"
        "LICENSE")
sha256sums=('64a2e9e4e04935e475c132b4a51a9bd0231a3165958ddc4f492e3aea68af597c'
            '1b3dcbb602bd8ffa5220b7340d4ed5acaa90634f12875cb522c298c174e97edc'
            '0b282b019ece14992b4472547c684c3057805b02da750d1558269ca489979531'
            'd7fa7468ebf10e9bf9938159b17e603a264cc948c339995cfcb47dd34cad5162')

package() {
    cd "$srcdir"
    install -Dm755 "mprisence" "$pkgdir/usr/bin/mprisence"
    install -Dm755 "mprisenced" "$pkgdir/usr/bin/mprisenced"
    install -Dm644 "mprisence.service" "$pkgdir/usr/lib/systemd/user/mprisence.service"
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
