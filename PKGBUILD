# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

# The `synth` AUR name is an unrelated data generator, so this package is namespaced under absmach-.

pkgname=absmach-synth-bin
pkgver=0.1.8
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
sha256sums_x86_64=('4941fc909bade82ba45e964672a3dc5f7dae3c6b8dd3533d075e97a2473696ff')
sha256sums_aarch64=('f1f82413dd39b675eb3daa06186166dbdac8e90f62cd4b2caa00218df6371d25')

package() {
  local arch_suffix=amd64
  [ "$CARCH" = aarch64 ] && arch_suffix=arm64

  install -Dm755 "$srcdir/synth-$pkgver-linux-$arch_suffix" "$pkgdir/usr/bin/synth"
  install -Dm644 "$srcdir/synth-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
