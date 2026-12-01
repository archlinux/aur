# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

pkgname=absmach-propeller-bin
pkgver=0.6.3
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
sha256sums_x86_64=(
  '6d490f4b368475e1b122bb46a0922fb02e9235497f11ce73218924a82c0fcf3a'
  '470cbd8df0fc193227ad5dd7728c129ef91f7c8d9b5d234891af2caa98d9771c'
  'de3338cdebf0da5c3d7bc327a8222d3eff99d045d07839717f2d74f9b9f10c75'
  '22a600b68a7599188e3cd412dfd8c4019c6579f5da8ef5fc13c10a031a22d53e'
)
sha256sums_aarch64=(
  '9ad99d6dd49a367e97d49ef384308a3371e3afda20c191d9742b3c9bb543b75e'
  'e93adf8e29715f9abdbd77ee7cf06c24acb00aaba1ec56efda37a81645581c14'
  'db68c68f34945b06400c9959544711bc8d7220c60bfd51acc9e81282d4060758'
  'b218fe6fb5c2166e7e9fe58520a7b48c37c3d6b82c9db32b569ef50ee128c8f8'
)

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
