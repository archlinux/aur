# Maintainer: Caleb Maclennan <caleb@alerque.com>
# Contributor: Michael J. Pento <mjpento@verizon.net>

pkgname=ruby-plist
_gemname=${pkgname#ruby-}
pkgver=3.7.3
pkgrel=1
pkgdesc='A library to manipulate Property List files'
arch=(any)
url="https://rubygems.org/gems/$_gemname"
license=(MIT)
depends=(ruby)
makedepends=(rubygems
             ruby-rdoc)
_archive="$_gemname-$pkgver"
source=("https://rubygems.org/downloads/$_archive.gem")
sha256sums=('97b60da3572a281d3247b615648a5a05d6b143ec5c90b33bce54fb0aa283606f')

package() {
	cd "$srcdir"
	local _gemdir="$(ruby -e'puts Gem.default_dir')"
	gem install --ignore-dependencies --no-user-install \
		-i "$pkgdir/$_gemdir" -n "$pkgdir/usr/bin" "${source[@]##*/}"
        rm "$pkgdir/$_gemdir/cache/${source[@]##*/}"
	local _licensedir="$pkgdir/usr/share/licenses/$pkgname/"
	install -d "$_licensedir"
	ln -s "/$_gemdir/gems/$_archive/LICENSE.txt" "$_licensedir/"
}
