# Maintainer: Ilaï Deutel <PlMWPh1WSmypRv0JQljz> (echo ... | tr 'A-Za-z' 'l-za-kL-ZA-K' | base64 -d)

pkgname=all-contributors-cli
_pkgscope='@all-contributors'
_pkgname='cli'
pkgver=7.2.1
pkgrel=1
pkgdesc="Automate acknowledging contributors to your open source projects"
arch=('any')
url="https://allcontributors.org/cli/"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("https://registry.npmjs.org/$_pkgscope/$_pkgname/-/$_pkgname-$pkgver.tgz")
noextract=("$_pkgname-$pkgver.tgz")
b2sums=('318d341dd16d02f4e0b468076928a51b400585b53712d2b92f707631d56bcabf35496c901243bca25f15a09e1e3a23a1b45942fc52ddb515c6ef54bc9889ad44')

package() {
  cd "$srcdir"

  npm install \
    --global \
    --ignore-scripts \
    --prefix "$pkgdir/usr" \
    --cache npm-cache \
    "$_pkgname-$pkgver.tgz"

  install -Dm 644 "$pkgdir/usr/lib/node_modules/$_pkgscope/$_pkgname/LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
