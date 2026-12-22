# Maintainer: Thien An Dang Thanh <thienandangthanh at gmail dot com>

pkgname=mender-artifact
provides=('mender-artifact')
conflicts=('mender-artifact')
pkgdesc="Mender.io utility to work with Mender Artifacts."
url="https://docs.mender.io/downloads/workstation-tools"
pkgver=4.4.2
pkgrel=1
# Distribution and revision of the upstream Debian package
_debdist=trixie
_debrel=1
arch=('x86_64')
license=('Apache-2.0')
# The upstream binary links against the OpenSSL 3 ABI (libssl.so.3)
depends=('glibc' 'openssl-3')
optdepends=('e2fsprogs: inspect and modify ext4 filesystem images'
            'mtools: inspect and modify FAT boot partitions'
            'dosfstools: check FAT boot partitions'
            'openssh: create snapshots from a running device')
options=('!strip' '!debug')

source=("$pkgname-$pkgver.deb::https://downloads.mender.io/repos/workstation-tools/pool/main/m/$pkgname/${pkgname}_$pkgver-$_debrel+debian+${_debdist}_amd64.deb")
sha256sums=('e878d3c1c12d6e18deb3c666aa63a98e5e122ae57d50b1132f2f44e238d19b29')

package() {
    bsdtar -xf data.tar.xz ./usr/bin/$pkgname
    install -Dm 755 usr/bin/$pkgname "$pkgdir"/usr/bin/$pkgname
}
