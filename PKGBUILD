# Maintainer: lucas007 <lucaszhou007@163.com>

# PyPI `blackboxprotobuf` module — absent from both the official repos and
# AUR, while douyin-spider-git imports it (lazy import in
# dy_apis/douyin_api.py get_conversation_list) to decode the private-message
# conversation protobuf. Published to AUR so yay can resolve the dependency
# of douyin-spider-git; still used as a repo_depends for chroot builds.
pkgname=python-blackboxprotobuf
_name=blackboxprotobuf
pkgver=1.0.1
pkgrel=2
pkgdesc='Decode arbitrary protobuf messages without a .proto definition'
arch=('any')
url='https://github.com/ydkhatri/blackboxprotobuf'
license=('MIT')
depends=('python' 'python-protobuf')
makedepends=('python-build' 'python-installer' 'python-setuptools')
source=("${_name}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/a5/39/d6a88c629f525113072625a6f8a15b4c5d17c17b47da3a208c6b1a1b23ce/${_name}-${pkgver}.tar.gz")
sha512sums=('2ae4a20d394cc220b57d42389cb561f30698cfaa5a49f9baaa8cca32acebf56dc06b4688114886077ac62dfc25bd2f84a0c8f4e8148e0b48238dd735dccf98bc')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
