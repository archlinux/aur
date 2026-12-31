# Maintainer: Pablo Palazon <git@ppalazon.dev>

pkgname=floci-cli-bin
pkgver=1.1.5
pkgrel=1
pkgdesc="Command-line interface for Floci local cloud emulators"
arch=('x86_64' 'aarch64')
url="https://github.com/floci-io/floci-cli"
license=('MIT')
depends=('glibc' 'zlib')
optdepends=(
  'docker: run and manage Floci emulator containers'
  'bash: using shell completions'
)
provides=('floci-cli')
conflicts=('floci-cli')
options=('!strip' '!debug')
source=("$pkgname-$pkgver-LICENSE.txt::https://raw.githubusercontent.com/floci-io/floci-cli/$pkgver/LICENSE")
source_x86_64=("floci-$pkgver-x86_64::$url/releases/download/$pkgver/floci-linux-amd64")
source_aarch64=("floci-$pkgver-aarch64::$url/releases/download/$pkgver/floci-linux-arm64")
noextract=("floci-$pkgver-x86_64" "floci-$pkgver-aarch64")
sha256sums=('76ab864e89fba40a87ed6ad64ca0abab6957e98c419930916db8825fd6109d8a')
sha256sums_x86_64=('4b1fc5e019a1c45a0fcb69482a5c7684bbc4e594bb4dac4d0fdb206f78358407')
sha256sums_aarch64=('ef7c6813d2513268a0016b316a4fea024b2bb975c1dde84877f2ae40c4274b2f')

prepare() {
  chmod +x "floci-$pkgver-$CARCH"
  FLOCI_NO_UPDATE_CHECK=1 "./floci-$pkgver-$CARCH" completion bash >floci.bash
  sed -i '1{/^#!\/usr\/bin\/env bash$/d}' floci.bash
}

check() {
  FLOCI_NO_UPDATE_CHECK=1 "./floci-$pkgver-$CARCH" --help >/dev/null
  bash -n floci.bash
}

package() {
  install -Dm755 "floci-$pkgver-$CARCH" "$pkgdir/usr/bin/floci"
  install -Dm644 floci.bash "$pkgdir/usr/share/bash-completion/completions/floci"
  install -Dm644 "$pkgname-$pkgver-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
