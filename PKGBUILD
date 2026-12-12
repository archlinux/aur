pkgname=sdns-bin
_pkgname=${pkgname%-bin}
pkgver=1.9.2
pkgrel=1
pkgdesc='Recursive DNS resolver server with DNSSEC support, focused on preserving privacy.'
arch=('x86_64')
# website: https://sdns.dev/
url="https://github.com/semihalev/$_pkgname"
license=('MIT')
makedepends=('go')
provides=("$_pkgname")
conflicts=("$_pkgname-git" "$_pkgname")
source=("$url/releases/download/v$pkgver/$_pkgname-${pkgver}_linux_amd64.tar.gz")
sha512sums=('760a89e8b8ad8d19e7137131ff6586a9a3fbb3427642a28c25087479c55502eae54af6cfd7af5c433977b73cf31be9694eefb3ca8d88e9417af290fc3d1c1b7f')

package() {
  cd "$_pkgname-${pkgver}_linux_amd64"

  # binary
  install -Dm 755 $_pkgname "$pkgdir/usr/bin/$_pkgname"
  # documentation
  install -Dm 644 -t "$pkgdir/usr/share/doc/$_pkgname/" README.md
  # license
  install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}

