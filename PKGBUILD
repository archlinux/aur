# Maintainer: aarto <aarto@aur.archlinux.org>
# Contributor: acxz <akashpatel2008 at yahoo dot com>

pkgname=python-rosbags
pkgver=0.11.11
pkgrel=2
pkgdesc='Pure Python library to read, modify, convert, and write rosbag files'
arch=(any)
url='https://gitlab.com/ternaris/rosbags'
license=('Apache-2.0')
depends=('python' 'python-apsw' 'python-lz4' 'python-numpy' 'python-ruamel-yaml' 'python-typing_extensions')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-setuptools-scm')
source=("git+https://gitlab.com/ternaris/rosbags.git#tag=v${pkgver}")
sha256sums=('a3ca695ebbbf8bfbad771a04a5969c6770d468fb3c6e1afe92a99de160ae30fd')

_pkgname=rosbags

build() {
  cd "$srcdir/$_pkgname"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$_pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
