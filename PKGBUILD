# Maintainer: Tree Davies <tdavies.aur@darkphysics.net>
# SPDX-License-Identifier: GPL-2.0-or-later

pkgname=udon
pkgver=0.067
pkgrel=1
epoch=0
pkgdesc="Minimalistic CLI based End to End Encrypted (E2EE) message passing tool/service."
arch=('any')
url="https://github.com/treedavies/udon"
license=('GPL2')
groups=()
depends=('openssl' 'python-psutil' 'python-beautifulsoup4' 'python-cffi'  'python-cryptography' 'python-daemon'  'protobuf' 'python-grpcio' 'python-grpcio-tools' 'grpc')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools>=40.8.0' 'python-wheel')
checkdepends=()
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=()
install=
changelog=
source=("https://github.com/treedavies/udon/archive/refs/tags/udon-v0.067.tar.gz")
noextract=()
sha256sums=("aab0dac49054f864d2c4ab1fb382563b292ceb68576c70869b5632e7504e7513")
validpgpkeys=()

build() {
	cd "udon-$pkgname-v$pkgver"

	# BUILD PROTOBUFFERS
	PROTO_PATH="src/udon"
	/usr/bin/python3 -m grpc_tools.protoc --proto_path=$PROTO_PATH udon.proto --python_out=$PROTO_PATH --grpc_python_out=$PROTO_PATH

	python -m build --wheel --no-isolation
}

package() {
	cd "udon-$pkgname-v$pkgver"
	python -m installer --destdir="$pkgdir" dist/*.whl

	chmod +x "$pkgdir"/usr/lib/python3.*/site-packages/udon/udon.py
	mkdir "$pkgdir"/usr/bin
	ln -s /usr/lib/python3.14/site-packages/udon/udon.py "$pkgdir"/usr/bin/udon
}


