# Maintainer: atvknox <atvknox at gmail dot com>
# Contributor: BIGBEASTISHANK <ishank at bigbeastishank dot com>

pkgname=bixsync-bin
pkgver=2.36.1
pkgrel=1
pkgdesc='A lightweight, peer-to-peer LAN folder synchronization tool written in Rust'
arch=('x86_64')
options=('!debug')
url='https://github.com/BIGBEASTISHANK/BixSync'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
install=bixsync-bin.install
source=(
  "bixsync-linux-x86_64-v${pkgver}::https://github.com/BIGBEASTISHANK/BixSync/releases/download/v${pkgver}/bixsync-linux-x86_64"
  "bixsync.png::https://bixsync.vercel.app/BixSync.png"
  "bixsync.service::https://github.com/BIGBEASTISHANK/BixSync/releases/download/v${pkgver}/bixsync.service"
  "COPYING::https://raw.githubusercontent.com/BIGBEASTISHANK/BixSync/master/COPYING"
)

sha256sums=('ecb62101f1173ccdcd642efd5dd77e34eb718564db94f3e9c245907d47266e6d'
            '212c62e393ed579f837717bc4bbd1911120a4f544a708b2ba3a1f4fe82c46f54'
            'adf9221cc2ce4af4ea50c9a11e10a14015d36a6f7a5db1e8481a28fbb1da62ae'
            '8b1ba204bb69a0ade2bfcf65ef294a920f6bb361b317dba43c7ef29d96332b9b')

package() {
  install -Dm755 "${srcdir}/bixsync-linux-x86_64-v${pkgver}" \
    "${pkgdir}/opt/bixsync/bixsync-linux-x86_64"

  install -d "${pkgdir}/usr/bin"
  ln -s /opt/bixsync/bixsync-linux-x86_64 "${pkgdir}/usr/bin/bixsync"

  install -Dm644 "${srcdir}/bixsync.png" \
    "${pkgdir}/usr/share/pixmaps/bixsync.png"

  install -Dm644 "${srcdir}/bixsync.service" \
    "${pkgdir}/usr/lib/systemd/user/bixsync.service"

  install -Dm644 "${srcdir}/COPYING" \
    "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
}
