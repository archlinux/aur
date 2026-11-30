# Maintainer: Elias Elwyn <a@jthvai.net>

pkgname=helm-ls-bin
_binname=helm_ls
pkgver=0.5.5
pkgrel=1
pkgdesc='Language server for Helm'
license=(MIT)

url="https://github.com/mrjosh/helm-ls"
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/mrjosh/helm-ls/v$pkgver/LICENSE")
source_x86_64=("$_binname-$pkgver::$url/releases/download/v$pkgver/helm_ls_linux_amd64")
sha256sums=('69fcf81ef258076793149979fba61e50f6fc64273c8192472ba7ab18f1616d71')
sha256sums_x86_64=('b99a078b0dcc8b63aac5b4cc6c34248bee6c66933cfa7e2fc2ed98f5a667a0e4')

arch=(x86_64)
depends=(glibc)
optdepends=('yaml-language-server: yamlls integration')
conflicts=(helm-ls)
provides=(helm-ls)
options=('!strip' '!debug')

package() {
  cd "$srcdir"
  install -Dm755 $_binname-$pkgver "$pkgdir/usr/bin/$_binname"
  install -Dm644 LICENSE-$pkgver -t "$pkgdir/usr/share/licenses/$pkgname"
}
