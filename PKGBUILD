# Maintainer: Lucas Schwiderski <lucas@lschwiderski.de>
_pkgname=sesh
pkgname=${_pkgname}-bin
pkgver=2.37.0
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
sha256sums_x86_64=('3c4cd942a4619657a35242ee9b0f3bfd5b6346559f16b9469ca5e66afff082d8')
sha256sums_aarch64=('3c4cd942a4619657a35242ee9b0f3bfd5b6346559f16b9469ca5e66afff082d8')
sha256sums_i686=('3c4cd942a4619657a35242ee9b0f3bfd5b6346559f16b9469ca5e66afff082d8')
sha256sums=('a489db7885d8d21cbe9940e8e3ee4a54176f508bd83a0a75eaa10a494a09695a')

package() {
    install -Dm755 $_pkgname "$pkgdir/usr/lib/$_pkgname/$_pkgname"
    install -Dm644 share/man/man1/sesh.1 "$pkgdir/usr/share/man/man1/${_pkgname}.1"
    install -Dm755 "$srcdir/${_pkgname}.sh" "$pkgdir/usr/bin/$_pkgname"
}
