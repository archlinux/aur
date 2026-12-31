# Maintainer: Lucas Sanchez Sagrado <lucsansag at gmail dot com>

pkgname=python-ztchooks
_name=${pkgname#python-}
pkgver=0.1.1
pkgrel=1
pkgdesc='Hook verification for hooks fired from ZeroTier central'
arch=('any')
url='https://github.com/zerotier/ztchooks-py'
license=('MPL-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name//-/_}/${_name//-/_}-$pkgver.tar.gz")
sha256sums=('f6cd5ebb3cf372832b7070f961365664490a8aa85b6c1857149f5c60ffa65f56')

build() {
  cd $_name-$pkgver
  python -m build --wheel --no-isolation
}

check() {
  cd $_name-$pkgver
  python -m unittest ztchooks/hook.py
}

package() {
  cd $_name-$pkgver
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
