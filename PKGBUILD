# Maintainer: gilcu3
# Contributor: Xavier Francisco <echo moc.liamg@ocsicnarf.n.reivax | rev>

pkgname=python-tokenizers-bin
_pkgname=tokenizers
pkgver=1.0.0
pkgrel=1
pkgdesc="Fast state-of-the-art tokenizers optimized for research and production (official wheel)"
arch=('x86_64' 'aarch64')
url="https://github.com/huggingface/tokenizers"
license=('Apache-2.0')
depends=('python' 'python-huggingface-hub')
makedepends=('python-installer')
provides=("python-tokenizers=$pkgver")
conflicts=('python-tokenizers')
options=('!strip')
_py=cp311
_whl_x86_64="$_pkgname-$pkgver-$_py-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl"
_whl_aarch64="$_pkgname-$pkgver-$_py-abi3-manylinux2014_aarch64.manylinux_2_17_aarch64.whl"
source_x86_64=("https://files.pythonhosted.org/packages/$_py/${_pkgname::1}/$_pkgname/$_whl_x86_64")
source_aarch64=("https://files.pythonhosted.org/packages/$_py/${_pkgname::1}/$_pkgname/$_whl_aarch64")
noextract=("$_whl_x86_64" "$_whl_aarch64")
sha256sums_x86_64=('18e87a922f1099519a03c72a515c9798dfdcce3d9cbd9e4d65f4459d958649dd')
sha256sums_aarch64=('0ba84fc11b68118f328844d99dc667fbf17fa8b884b1c52df19edd9d59bf0f0b')

package() {
  local _whl="_whl_${CARCH}"
  python -m installer --destdir="$pkgdir" "$srcdir/${!_whl}"
}
