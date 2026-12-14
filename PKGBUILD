# Maintainer: Anomaly <releases@anoma.ly>
pkgname=casket-sandbox-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Native build isolation for cooperative build processes'
arch=('x86_64')
url='https://anoma.ly/release/casket/cli/stable.json'
license=('LicenseRef-proprietary')
depends=('glibc>=2.36')
conflicts=('casket')
options=('!strip' '!debug')
source=('https://anoma.ly/release/casket/files/e516ec7fc9d4675de8ebc45266118bdedaaf3a9a6165f8f57dcf52bb4039727b/casket-0.1.0-linux-x64.tar.gz')
sha256sums=('e516ec7fc9d4675de8ebc45266118bdedaaf3a9a6165f8f57dcf52bb4039727b')

package() {
    install -Dm755 "$srcdir/casket" "$pkgdir/usr/bin/casket"
}
