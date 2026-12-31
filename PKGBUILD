# Maintainer: goetzc
# Maintainer: James P. Harvey <jamespharvey20 at gmail dot com>
# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>
# Maintainer: gesh <gesh@gesh.uni.cx>

pkgname=python-spotipy
_pkgname="${pkgname#python-}"
pkgver=2.26.1
pkgrel=1
pkgdesc='A light weight Python library for the Spotify Web API'
arch=('any')
url='https://github.com/spotipy-dev/spotipy'
license=('MIT')
depends=(python python-requests python-redis python-urllib3)
makedepends=(python-build python-installer python-setuptools)
optdepends=('python-pymemcache: to store auth tokens in Memcached')
checkdepends=(python-pytest)
conflicts=("$pkgname-git")
source=("$pkgname-$pkgver.tar.gz::https://github.com/spotipy-dev/spotipy/archive/$pkgver.tar.gz")
b2sums=('2cb50732d225bb45f7b96591d7e4421af5af0a8d9513f9bd6eac79ab899cf2946a9823f6b1f59bb2b8765c7b94f1a862b9962327b49e851ad8e30267d6a609a2')

build() {
    cd "$_pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$_pkgname-$pkgver"
    python -m pytest
}

package() {
    cd "$_pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE.md -t "$pkgdir/usr/share/licenses/$pkgname"
}
