# Maintainer: ibrokemypie <ibrokemypie@bastardi.net>
pkgname=python-yummyanime
_name=${pkgname#python-}
pkgver=1.1.2
pkgrel=1
pkgdesc="YummyAnime library"
arch=('any')
url="https://github.com/yummyanime/YummyAPI"
license=('MIT')
depends=('python' 'python-beautifulsoup4' 'python-aiohttp' 'python-json5')
makedepends=('python-installer')
source=("https://files.pythonhosted.org/packages/3d/ba/639e5f33032f7602a2ff5a7ea809d9e3f6feeed0cace3aeae4293b6111db/yummyanime-1.1.2-py3-none-any.whl")
sha256sums=('ab3e0bcd8f75b8c1b88a5bc12d32b0a9021d260701ed973978d64ab341d695c1')

package() {
	python -m installer --destdir="$pkgdir" "${_name}-${pkgver}-py3-none-any.whl"
	local site_packages
	site_packages=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
	install -Dm644 "$pkgdir$site_packages/${_name}-${pkgver}.dist-info/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}




