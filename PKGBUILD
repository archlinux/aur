# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

# The `synth` AUR name is an unrelated data generator, so this package is namespaced under absmach-.

pkgname=absmach-synth-bin
pkgver=0.1.7
pkgrel=1
pkgdesc='Open-source circuit compiler for engineers and AI agents'
arch=(x86_64 aarch64)
url='https://github.com/absmach/synth'
license=(Apache-2.0)
depends=(gcc-libs glibc)
conflicts=(synth synth-bin synth-git)
options=(!debug)
source=("synth-$pkgver-LICENSE::https://raw.githubusercontent.com/absmach/synth/v$pkgver/LICENSE")
source_x86_64=("synth-$pkgver-linux-amd64::https://github.com/absmach/synth/releases/download/v$pkgver/synth-linux-amd64")
source_aarch64=("synth-$pkgver-linux-arm64::https://github.com/absmach/synth/releases/download/v$pkgver/synth-linux-arm64")
sha256sums=('0ebe78cbd230f066a0004ec5016574c562345d63b0a0fedd0a5000cf9236a582')
sha256sums_x86_64=('4cd783516870e21b1d7b02b950488b529ad292e7d7cd54ca8444fd81a6440538')
sha256sums_aarch64=('efa44cecf6a42650f1882e994d512029eec4083d43c61a7aec719b4e827dae62')

package() {
  local arch_suffix=amd64
  [ "$CARCH" = aarch64 ] && arch_suffix=arm64

  install -Dm755 "$srcdir/synth-$pkgver-linux-$arch_suffix" "$pkgdir/usr/bin/synth"
  install -Dm644 "$srcdir/synth-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
