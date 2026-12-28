# Maintainer: Caleb Maclennan <caleb@alerque.com>

# Upstream made release announcement but no tag, waiting for scheme
_sha=e93cc36366a262c23b44b7fc4f79c11f91d678eb

_fname=amiri2
_pname=Amiri2
pkgbase=$_fname-font
pkgname=(ttf-$_fname)
pkgver=0
pkgrel=0
pkgdesc='a body text Naskh typeface, a re-engineered successor to Amiri'
arch=(any)
url=https://github.com/aliftype/$_fname
license=(AGPL-3.0-only)
provides=("$pkgbase")
# _archive="$_fname-$pkgver"
_archive="$_fname-$_sha"
source=("$url/archive/$_sha/$_archive.tar.gz")
sha256sums=('5d319a87f95f8db4c46021f7fe66ecf3bf8f8aade06f8615b6e219af1e0b51bc')

package_ttf-amiri2() {
	cd "$_archive"
	install -Dm0644 -t "$pkgdir/usr/share/fonts/TTF/" fonts/*.ttf
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE AUTHORS.txt
}
