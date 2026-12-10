# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cc-downloader-bin
pkgver=1.1.2
pkgrel=1
pkgdesc="Polite downloader for Common Crawl data"
arch=('x86_64' 'aarch64')
url="https://github.com/commoncrawl/cc-downloader"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cc-downloader-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cc-downloader-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('80f584c54eb7a4d52f814f95e5b92727fa69eb8c0a435a519d1bfff51a1050a3')
sha256sums_aarch64=('98031a6963172c45fee790078d383ae2a239cbb80824f6d5c6ace62f7e41418a')

package() {
  install -Dm755 "cc-downloader" "${pkgdir}/usr/bin/cc-downloader"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
