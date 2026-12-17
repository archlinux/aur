# Maintainer: Lucas Schwiderski <lucas@lschwiderski.de>
_pkgname=sesh
pkgname=${_pkgname}-bin
pkgver=2.38.0
pkgrel=1
pkgdesc="Smart session manager for the terminal"
arch=("x86_64" "aarch64" "i686")
url="https://github.com/joshmedeski/sesh"
license=("MIT")
depends=("zoxide" "tmux")
provides=('sesh')
conflicts=('sesh')
source_x86_64=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}_Linux_x86_64.tar.gz")
source_i686=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}_Linux_i386.tar.gz")
source_aarch64=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}_Linux_arm64.tar.gz")
source=("${_pkgname}.sh")
sha256sums_x86_64=('a7f5b821501e726bef763f4f1d76b7e31440a6072cbe78e75d6d05433894bb26')
sha256sums_aarch64=('2480ef91e248fb55d716f64dbde170a64c3b36b9a88555277fd5ce826969b554')
sha256sums_i686=('d410364c79f07d4e28ef81cdf53d4332093c4f5470dd4a8fb133714b3e9a1b09')
sha256sums=('a489db7885d8d21cbe9940e8e3ee4a54176f508bd83a0a75eaa10a494a09695a')

package() {
    install -Dm755 $_pkgname "$pkgdir/usr/lib/$_pkgname/$_pkgname"
    install -Dm644 share/man/man1/sesh.1 "$pkgdir/usr/share/man/man1/${_pkgname}.1"
    install -Dm755 "$srcdir/${_pkgname}.sh" "$pkgdir/usr/bin/$_pkgname"
}
