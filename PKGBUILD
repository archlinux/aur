# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=seekdb-bin
pkgver=1.4.1.1
pkgrel=1
pkgdesc="The AI-Native Search Database"
arch=('x86_64' 'aarch64')
url="https://github.com/oceanbase/seekdb"
license=('Apache-2.0')
depends=('glibc' 'libaio')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_tag="v1.4.1+hotfix.1"
_dl="${url}/releases/download/${_tag//+/%2B}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/seekdb-binary-${pkgver}-linux-x86_64-glibc2.17-20261204T093553Z-sdb5134733b0fd7.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/seekdb-binary-${pkgver}-linux-aarch64-glibc2.17-20261204T094447Z-sdb5134733b0fd7.tar.gz")
sha256sums_x86_64=('48c14adffee6e3a195b8305888c4fb5da6f4cd98e5293bae6ffc0c6e9cd9bcdd')
sha256sums_aarch64=('26effe00ff40cf824dcb1dab65a5a12e36f3191514282d6a82968fc536087f3b')

package() {
  install -Dm755 "bin/seekdb" "${pkgdir}/usr/bin/seekdb"
  install -Dm755 "lib/seekdb/libaio.so.1" "${pkgdir}/usr/bin/libaio.so.1"
  install -Dm644 "licenses/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "licenses/gcc-libgomp/COPYING.RUNTIME" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "licenses/gcc-libgomp/COPYING3" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "licenses/jemalloc/COPYING" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "licenses/openssl-3/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "licenses/pthreads4w/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "share/seekdb/licenses/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "share/seekdb/licenses/gcc-libgomp/COPYING.RUNTIME" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "share/seekdb/licenses/gcc-libgomp/COPYING3" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "share/seekdb/licenses/jemalloc/COPYING" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "share/seekdb/licenses/openssl-3/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "share/seekdb/licenses/pthreads4w/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
