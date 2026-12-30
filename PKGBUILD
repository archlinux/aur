# Maintainer: umceko <umutcevdetkocak@gmail.com>

pkgname=akort-design-bin
_pkgname=akort-design
pkgver=1.5.0
pkgrel=1
pkgdesc="Pure-Rust headless UI design engine, .fig codec, linter, and MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/akort-org/akort-design"
license=('MIT AND OFL-1.1 AND ISC')
depends=('glibc' 'libgcc')
optdepends=('vulkan-icd-loader: GPU-accelerated Vulkan rendering backend')
provides=('akort-design')
conflicts=('akort-design')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-v$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4973068a602a167141d48e8ef6e20ff812be5a8e53ad485b3af73a93e79e7824')
sha256sums_aarch64=('db39487cecd527c8b9399121b42c4277acd06dab57214304e15bb5a4791784aa')

check() {
  cd "$_pkgname-v$pkgver-$CARCH-unknown-linux-gnu"
  local out
  out="$("./$_pkgname" --version)"
  [ "$out" = "$_pkgname $pkgver" ]
}

package() {
  cd "$_pkgname-v$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE THIRD_PARTY_NOTICES.md licenses/OFL-*.txt licenses/Lucide-LICENSE.txt \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}
