# Maintainer: Tom Hacohen <tom@stosb.com>
# Contributor: David Runge <dave@sleepmap.de>

pkgname=etesync-dav
pkgver=0.38.0
pkgrel=1
pkgdesc="A CalDAV and CardDAV adapter for EteSync"
arch=('any')
url="https://github.com/etesync/etesync-dav/"
license=('GPL-3.0-only')
depends=(
         'python'
         'python-appdirs'
         'python-cryptography'
         'python-etesync'
         'python-etebase>=0.33.0'
         'python-flask'
         'python-flask-wtf'
         'python-msgpack'
         'python-peewee'
         'python-pysocks'
         'python-requests'
         'python-vobject'
         'python-wtforms'
         'radicale>=3.9.4'
)
replaces=('python-radicale-storage-etesync')
makedepends=('python-build' 'python-installer' 'python-hatchling')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('3c511a3e48ae357511665a18c09023242af9596252a14d98c084d220082beed0')

build() {
  cd "${pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${pkgname}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -t "${pkgdir}/usr/share/doc/${pkgname}" \
    -vDm644 {ChangeLog.md,README.md}

  install -Dm644 examples/systemd-user/etesync-dav.service "${pkgdir}/usr/lib/systemd/user/etesync-dav.service"
}
