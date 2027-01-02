# Maintainer: noraj <printf %s 'YWxleGFuZHJlLnphbm5pQGV1cm9wZS5jb20='|base64 -d>

pkgname=sdns-bin
_pkgname=${pkgname%-bin}
pkgver=1.9.4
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
sha512sums=('4cd855c10d4cee6a43e0ce41f97ae2074bbb1b8ba28e683c007fc91c126741050cdb63675049460e001eecfa9adab35a456630fb91303224b709ac1bb41b52eb')

package() {
  cd "$_pkgname-${pkgver}_linux_amd64"

  # binary
  install -Dm 755 $_pkgname "$pkgdir/usr/bin/$_pkgname"
  # documentation
  install -Dm 644 -t "$pkgdir/usr/share/doc/$_pkgname/" README.md
  # license
  install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}

