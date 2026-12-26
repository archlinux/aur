# Maintainer: gilcu3
# Contributor: Xavier Francisco <echo moc.liamg@ocsicnarf.n.reivax | rev>

pkgname=python-tokenizers-bin
_pkgname=tokenizers
pkgver=1.0.1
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
sha256sums_x86_64=('e2ae2080ccb2cd967f66f89e1912ba88d1da565477c7fd5fd91f2e49e9f4a751')
sha256sums_aarch64=('b5a896c9529380632941d275f11039c5ec137f934544d040fd0269019c63a8fa')

package() {
  local _whl="_whl_${CARCH}"
  python -m installer --destdir="$pkgdir" "$srcdir/${!_whl}"
}
