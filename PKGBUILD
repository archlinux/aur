# Maintainer: robertfoster

pkgname=python-epitran
pkgver=1.36.0 # renovate: datasource=github-tags depName=dmort27/epitran
pkgrel=1
pkgdesc="A library and tool for transliterating orthographic text as IPA (International Phonetic Alphabet)."
arch=('any')
depends=('python' 'python-marisa-trie' 'python-panphon' 'python-regex' 'python-requests')
makedepends=('python-setuptools')
url="https://github.com/dmort27/epitran"
license=('MIT')
options=(!emptydirs)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v$pkgver.tar.gz")

package() {
  cd ${pkgname##python-}-$pkgver

  python setup.py install --root="$pkgdir" --optimize=1
}

sha256sums=('46f3f04e81d6cab5b0daf4bdb8f82f4ada90415bf4b9fa19f4e5dd4b71892a6e')
