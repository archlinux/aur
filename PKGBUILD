# Maintainer: Ilaï Deutel <PlMWPh1WSmypRv0JQljz> (echo ... | tr 'A-Za-z' 'l-za-kL-ZA-K' | base64 -d)

pkgname=all-contributors-cli
_pkgscope='@all-contributors'
_pkgname='cli'
pkgver=7.2.2
pkgrel=1
pkgdesc="Automate acknowledging contributors to your open source projects"
arch=('any')
url="https://allcontributors.org/cli/"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("https://registry.npmjs.org/$_pkgscope/$_pkgname/-/$_pkgname-$pkgver.tgz")
noextract=("$_pkgname-$pkgver.tgz")
b2sums=('aa177fc7d349d18629e293cf2c212eca7516a8dc1e4a9c5c6a0aa9c0ab1fa51493abe9b4446b87431a2de7714283a8812b4a70e1d3ff036d22c6932823d91fea')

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
