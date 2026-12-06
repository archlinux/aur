# Maintainer: jamezrin <mrjaime1999@gmail.com>
pkgname=outpace-bin
pkgver=1.5.1
pkgrel=1
pkgdesc='Open-source streaming engine for public Acestream content'
arch=('x86_64' 'aarch64' 'armv7h' 'armv6h' 'riscv64')
url='https://github.com/outpace-stream/outpace-engine'
license=('AGPL-3.0-or-later')
optdepends=('ffmpeg: audio normalization and optional media processing')
provides=("outpace=${pkgver}")
conflicts=('outpace' 'acestream-engine')
backup=('etc/outpace/outpace.env')
options=('!strip' '!debug')
source=('outpace.service' 'outpace.env' 'outpace.sysusers')
sha256sums=('4887ef4e711cfe14c818e10b6bbed036c63340dcae51b410c236e96b12f6acd2'
            '361db0601e330fa257451b2d0070956cfa12fcff317e7927b29747e5d833fef5'
            '1c8db166cd12f6b57566cdd28d8346ffbcc182cf4c0ad941465633d5a5c4c2bf')
source_x86_64=("${url}/releases/download/v${pkgver}/outpace-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('acfa86822cfc95b5c2854478c039481c1c634d5eab928bb6250d761e1402b07b')
source_aarch64=("${url}/releases/download/v${pkgver}/outpace-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_aarch64=('e5418b8fbc1a3970c23a15497f570fe95eec7558c52896fb7734e828b0673213')
source_armv7h=("${url}/releases/download/v${pkgver}/outpace-${pkgver}-armv7-unknown-linux-musleabihf.tar.gz")
sha256sums_armv7h=('2c9c7bf8bc481ab8aa3401116b5811986c72e25794123b82df840699938db755')
source_armv6h=("${url}/releases/download/v${pkgver}/outpace-${pkgver}-arm-unknown-linux-musleabihf.tar.gz")
sha256sums_armv6h=('8311fe47238e57e9233fe422d24cee0ffe2ce6d930e64887c740f4aaad097a80')
source_riscv64=("${url}/releases/download/v${pkgver}/outpace-${pkgver}-riscv64gc-unknown-linux-musl.tar.gz")
sha256sums_riscv64=('30761a057b9eb290ce8d944944e298b1b93ff53550e556f7d2b730f5849f651c')

package() {
  local target
  case "$CARCH" in
    x86_64) target=x86_64-unknown-linux-musl ;;
    aarch64) target=aarch64-unknown-linux-musl ;;
    armv7h) target=armv7-unknown-linux-musleabihf ;;
    armv6h) target=arm-unknown-linux-musleabihf ;;
    riscv64) target=riscv64gc-unknown-linux-musl ;;
  esac
  local release="outpace-${pkgver}-${target}"
  install -Dm755 "$release/outpace" "$pkgdir/usr/bin/outpace"
  install -Dm644 "$release/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$release/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 outpace.service "$pkgdir/usr/lib/systemd/system/outpace.service"
  install -Dm644 outpace.sysusers "$pkgdir/usr/lib/sysusers.d/outpace.conf"
  install -Dm644 outpace.env "$pkgdir/etc/outpace/outpace.env"
}
