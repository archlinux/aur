# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

pkgname=absmach-propeller-bin
pkgver=0.6.4
pkgrel=1
pkgdesc='WebAssembly workload orchestrator for the cloud-edge continuum'
arch=(x86_64 aarch64)
url='https://github.com/absmach/propeller'
license=(Apache-2.0)
depends=(gcc-libs glibc openssl tpm2-tss)
provides=(propeller propeller-cli)
conflicts=(propeller propeller-bin propeller-git)
options=(!strip !debug)
source=("propeller-$pkgver-LICENSE::https://raw.githubusercontent.com/absmach/propeller/v$pkgver/LICENSE")
source_x86_64=(
  "propeller-$pkgver-cli-amd64::https://github.com/absmach/propeller/releases/download/v$pkgver/cli-linux-amd64"
  "propeller-$pkgver-manager-amd64::https://github.com/absmach/propeller/releases/download/v$pkgver/manager-linux-amd64"
  "propeller-$pkgver-proplet-amd64::https://github.com/absmach/propeller/releases/download/v$pkgver/proplet-linux-amd64"
  "propeller-$pkgver-proxy-amd64::https://github.com/absmach/propeller/releases/download/v$pkgver/proxy-linux-amd64"
)
source_aarch64=(
  "propeller-$pkgver-cli-arm64::https://github.com/absmach/propeller/releases/download/v$pkgver/cli-linux-arm64"
  "propeller-$pkgver-manager-arm64::https://github.com/absmach/propeller/releases/download/v$pkgver/manager-linux-arm64"
  "propeller-$pkgver-proplet-arm64::https://github.com/absmach/propeller/releases/download/v$pkgver/proplet-linux-arm64"
  "propeller-$pkgver-proxy-arm64::https://github.com/absmach/propeller/releases/download/v$pkgver/proxy-linux-arm64"
)
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('c59a0378830ae3b92f1aa0b2ad8f185cdf430bdb4657b021ee4cd97b028242b3'
                   'e7968a64fc29233efb3f7135bb5f61256eb7fade6ecf035a4153b1db1268a6da'
                   '31a810cfb5fa9872180135ecbda061ca9e078c132df6a8ac9179a16f9453728b'
                   '8a0baccb4028adc13332ce6ed229b9987347c452739827531e67c7ae140cc1ac')
sha256sums_aarch64=('eef22770ede80eee824a0570bac80ac8eb92ce2c54704b3df4fa145bbbe5aaf9'
                    '8587777356135f85047a5eae25217beed34b27ff3480e816e5dc7061dffb4e7d'
                    '126657add360a501285f889f01f2bcd2cbb87d797df232a63039a60bea0f1ec6'
                    '394bc0c2e2cc256ad41f7c48dc1e16e48cbbdfaba6614aab2d26f4f0a8e81ddd')

package() {
  local arch_suffix=amd64
  [ "$CARCH" = aarch64 ] && arch_suffix=arm64

  install -Dm755 "$srcdir/propeller-$pkgver-cli-$arch_suffix" "$pkgdir/usr/bin/propeller-cli"
  ln -s propeller-cli "$pkgdir/usr/bin/propeller"
  install -Dm755 "$srcdir/propeller-$pkgver-manager-$arch_suffix" "$pkgdir/usr/bin/propeller-manager"
  install -Dm755 "$srcdir/propeller-$pkgver-proplet-$arch_suffix" "$pkgdir/usr/bin/propeller-proplet"
  install -Dm755 "$srcdir/propeller-$pkgver-proxy-$arch_suffix" "$pkgdir/usr/bin/propeller-proxy"
  install -Dm644 "$srcdir/propeller-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
