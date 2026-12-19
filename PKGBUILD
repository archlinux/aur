# Maintainer: xTom <packages@xtom.com>
# Maintainer: Xiufeng Guo <i@m.ac>
pkgname=rdap-bin
pkgver=1.1.4
pkgrel=1
pkgdesc="RDAP (Registration Data Access Protocol) client and API server - prebuilt binary"
arch=('x86_64' 'aarch64')
url="https://github.com/xtomcom/rdap"
license=('MIT')
depends=('gcc-libs')
provides=('rdap')
conflicts=('rdap')
backup=('etc/default/rdap')
options=('!strip' '!debug')
source_x86_64=("$pkgname-$pkgver-x86_64.deb::$url/releases/download/v$pkgver/rdap_${pkgver}_amd64.deb")
source_aarch64=("$pkgname-$pkgver-aarch64.deb::$url/releases/download/v$pkgver/rdap_${pkgver}_arm64.deb")
sha256sums_x86_64=('38c5270a9d192e6346c2248397400e4fcc226b3949da0b90c5ede9bc60b57c66')
sha256sums_aarch64=('1167812c54f4287a798676732d09cae0e232da72cef5907c7c72fb94d81eaaf0')

package() {
    cd "$srcdir"

    # Extract deb package
    bsdtar -xf data.tar.*

    # Install files
    install -Dm755 usr/bin/rdap "$pkgdir/usr/bin/rdap"
    install -Dm644 usr/lib/systemd/system/rdap.service "$pkgdir/usr/lib/systemd/system/rdap.service"
    install -Dm600 etc/default/rdap "$pkgdir/etc/default/rdap"
}
