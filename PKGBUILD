# Maintainer: Stefan Gehr <stefan@gehr.xyz>

_pyname=krpc
pkgname=python-krpc
pkgver=0.9.0
pkgrel=1
pkgdesc="Client library for kRPC, a Remote Procedure Call server for Kerbal Space Program"
url="https://github.com/krpc/krpc"
license=('LGPL-3.0-only')
arch=('any')
depends=('python' 'python-protobuf')
makedepends=('python-installer')
noextract=("$_pyname-$pkgver-py3-none-any.whl")
source=("https://github.com/krpc/krpc/releases/download/v$pkgver/$_pyname-$pkgver-py3-none-any.whl")
sha256sums=('5d483287adae74df2dff7570b0ca885b256ab0a06ee7766cb0072a405e7d02cc')

package() {
	python -m installer --destdir="$pkgdir" "$_pyname-$pkgver-py3-none-any.whl"
}
