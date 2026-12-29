# Maintainer: MilesONerd <projects@milesonerd.aleeas.com
pkgname=mondf-bin
pkgver=0.4.0
pkgrel=1
pkgdesc='Small dotfiles manager (prebuilt binary)'
arch=('x86_64' 'aarch64' 'riscv64')
url='https://gitlab.com/MilesONerd/mondf'
license=('MIT OR Apache-2.0')
provides=('mondf')
conflicts=('mondf')
options=('!strip')
source=("LICENSE-MIT-$pkgver::https://raw.githubusercontent.com/MilesONerd/mondf/v0.4.0/LICENSE-MIT" "LICENSE-APACHE-$pkgver::https://raw.githubusercontent.com/MilesONerd/mondf/v0.4.0/LICENSE-APACHE")
source_x86_64=("mondf-$pkgver-x86_64::https://github.com/MilesONerd/mondf/releases/download/v0.4.0/mondf-x86_64-linux-musl-packaged")
source_aarch64=("mondf-$pkgver-aarch64::https://github.com/MilesONerd/mondf/releases/download/v0.4.0/mondf-aarch64-linux-musl-packaged")
source_riscv64=("mondf-$pkgver-riscv64::https://github.com/MilesONerd/mondf/releases/download/v0.4.0/mondf-riscv64-linux-musl-packaged")
sha256sums=('dce4c138412f42f92becc48bb2283378608cccc6dff7bb41c76651f87983c0e9' 'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('942d0b0fbc42607cc5daaac4927a63f03dcf6e77cf592239f13df728debf2197')
sha256sums_aarch64=('14529e9c00fbab42ad8c9d8bb0c98d6431b7be2e4d559de42db6434b53a67c5f')
sha256sums_riscv64=('6b041f40689c6ffab9675835d053f2aa23e2587ec107375d64e7b22dd3da0e8e')

package() {
  install -Dm755 "$srcdir/mondf-$pkgver-$CARCH" "$pkgdir/usr/bin/mondf"
  install -Dm644 "$srcdir/LICENSE-MIT-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 "$srcdir/LICENSE-APACHE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
