# Maintainer: aevre <95831682+aevre@users.noreply.github.com>

pkgname=lazyclash-bin
pkgver=0.4.0
pkgrel=1
pkgdesc='A terminal UI for Mihomo (Clash Meta) with a familiar GUI experience'
arch=('x86_64' 'aarch64')
url='https://github.com/lazyclash/lazyclash'
license=('MIT')

source_x86_64=(
  "LICENSE::https://raw.githubusercontent.com/lazyclash/lazyclash/v${pkgver}/LICENSE"
  "https://github.com/lazyclash/lazyclash/releases/download/v${pkgver}/lazyclash_v${pkgver}_linux_amd64.gz"
)
sha256sums_x86_64=('a3927b414994201f283cf636bd8f566aa6d941f835fcc9f61825852e0d3a9eb3'
                   '7b3f9c64cf56375ee38bf1693634a4f0c6d91dfb5e5202810b96f5806f269db4')
sha256sums_aarch64=('a3927b414994201f283cf636bd8f566aa6d941f835fcc9f61825852e0d3a9eb3'
                    'dca649dd1b26223c60a86351205d12eeeb9f945cd273ef69b22ed63a68eb310d')

source_aarch64=(
  "LICENSE::https://raw.githubusercontent.com/lazyclash/lazyclash/v${pkgver}/LICENSE"
  "https://github.com/lazyclash/lazyclash/releases/download/v${pkgver}/lazyclash_v${pkgver}_linux_arm64.gz"
)

_arch=amd64
[[ $CARCH == aarch64 ]] && _arch=arm64

package() {
  gzip -dc "$srcdir/lazyclash_v${pkgver}_linux_${_arch}.gz" >"$srcdir/lazyclash"
  install -Dm755 "$srcdir/lazyclash" "$pkgdir/usr/bin/lazyclash"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
