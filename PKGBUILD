# Maintainer: ibrokemypie <ibrokemypie@bastardi.net>
pkgname=python-yummyanime
_name=${pkgname#python-}
pkgver=1.1.1
pkgrel=1
pkgdesc="YummyAnime library"
arch=('any')
url="https://github.com/IM1corp/YummyAPI"
license=('MIT')
depends=('python' 'python-beautifulsoup4' 'python-aiohttp' 'python-json5')
makedepends=('python-installer')
source=("https://files.pythonhosted.org/packages/8b/78/82b214e5d844b5725663fa32c5f16f2ac16d6ed705a5d5947d8214f4f3f8/yummyanime-1.1.1-py3-none-any.whl")
sha256sums=('49c0e9838bde727afe40a9ebf5b33c3d48b7ffff7773dbee531e6f9d4c86fe01')

package() {
	python -m installer --destdir="$pkgdir" "${_name}-${pkgver}-py3-none-any.whl"
	local site_packages
	site_packages=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
	install -Dm644 "$pkgdir$site_packages/${_name}-${pkgver}.dist-info/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}




