# Contributor: libele <libele@disroot.org>
# Contributor: Schroedinger <1181822466 at qq dot com>
# Contributor: dacoit <dacoit at tuta.io>
# Contributor: Andreas B. Wagner <AndreasBWagner@pointfree.net>
# Contributor: Aaron Schaefer <aaron@elasticdog.com>
# Contributor: Evan Gates <evan.gates at gmail dot com>
# Contributor: Vardyr <vardyr.al at insocada dot com>

pkgname=woof
pkgver=20260114
pkgrel=1
pkgdesc='ad-hoc single file webserver; Web Offer One File'
arch=('any')
url="https://codeberg.org/nomis/woof"
license=('GPL-2.0-or-later')
depends=('python3')
makedepends=('git')
source=(git+https://codeberg.org/nomis/woof.git#tag=woof-${pkgver})
b2sums=('578cfcefaadaef135c0724d673b55fd78e2d8d7fb7e3a4cdee8b45192a53f4e6f6f5966ca4009bf9a5d71959bebacab6c35b158a3a41fe4fc7886e3c2a8b9267')


package() {
    cd "$pkgname"
    install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 doc/${pkgname}.1 -t "${pkgdir}/usr/share/man/man1"
}
