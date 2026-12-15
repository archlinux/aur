# Maintainer: Patrick Bergner <aur-contact@rldn.de>
pkgname=bond-bin
pkgver=2.4.0
pkgrel=1
pkgdesc='Encrypted, quantum-safe and repairable backups for storage you have no reason to trust'
arch=('x86_64' 'aarch64')
url='https://github.com/patrickbergner/bond'
# BOND's own license, then the terms of the 7-Zip build embedded in the binary
license=('MIT' 'LGPL-2.1-or-later' 'BSD-3-Clause' 'BSD-2-Clause' 'LicenseRef-unRAR')
provides=("bond=$pkgver")
conflicts=('bond')
# The release binaries are already stripped (-s -w); install them unchanged
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/bond-$pkgver-linux-amd64.zip")
source_aarch64=("$url/releases/download/v$pkgver/bond-$pkgver-linux-arm64.zip")
sha256sums_x86_64=('081cd5dddedbcd6e34f72d409040a3308e7ce30132368b01ca1b3ff62d53ae2b')
sha256sums_aarch64=('b2be0c4f66cc106780c0ca1198e5c53514302fb71f75026fb7263c94b411a787')

package() {
    cd "bond-$pkgver"
    install -Dm755 bond -t "$pkgdir/usr/bin"
    install -Dm644 readme.txt config.sample.json -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 LICENSE LICENSES-third-party.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
