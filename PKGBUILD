# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ckb-bin
_pkgname=ckb
pkgver=0.210.0
pkgrel=1
pkgdesc="Full node for the Nervos CKB layer 1 blockchain"
arch=('x86_64' 'aarch64')
url="https://github.com/nervosnetwork/ckb"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
optdepends=('ckb-cli: command-line wallet and RPC client')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ckb_v${pkgver}_x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ckb_v${pkgver}_aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('68a94c191109bae172f8dcb71828dbdf0383e2c314e0658743db217472b27bdf')
sha256sums_aarch64=('dad07124d695c3e803c1ce3998f98932e94a6884c39346ab003747b3825c6bfe')

package() {
  cd "ckb_v${pkgver}_${CARCH}-unknown-linux-gnu"
  install -Dm755 ckb -t "${pkgdir}/usr/bin"
  for _unit in ckb ckb-miner; do
    sed 's|/usr/local/bin/ckb|/usr/bin/ckb|' "init/linux-systemd/${_unit}.service" | \
      install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/${_unit}.service"
  done
  printf 'u ckb - "Nervos CKB node" /var/lib/ckb\n' | install -Dm644 /dev/stdin "${pkgdir}/usr/lib/sysusers.d/ckb.conf"
  printf 'd /var/lib/ckb 0750 ckb ckb -\n' | install -Dm644 /dev/stdin "${pkgdir}/usr/lib/tmpfiles.d/ckb.conf"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  cp -r --no-preserve=ownership docs "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
