# Maintainer: umceko <umutcevdetkocak@gmail.com>

pkgname=akort-design-bin
_pkgname=akort-design
pkgver=1.4.0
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
sha256sums_x86_64=('ffcd44f083698baf92f9a9ead5fea46ef877f59e660fdff1d374e77d7c498c37')
sha256sums_aarch64=('22b8315ab06fec4e9e19aa6342d2e8f639f8f2f9f4175af22475bb47c48818ec')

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
