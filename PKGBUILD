# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=trusted-firmware-a-tools
_name=trusted-firmware-a
pkgver=2.16.0
pkgrel=1
pkgdesc="Trusted Firmware-A host tools: fiptool, cert_create and encrypt_fw"
arch=('x86_64' 'aarch64')
url="https://www.trustedfirmware.org/projects/tf-a/"
license=('BSD-3-Clause')
depends=('openssl' 'openssl-3')
provides=('fiptool')
source=("$_name-$pkgver.tar.gz::https://github.com/TrustedFirmware-A/trusted-firmware-a/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d6973fd46089aade8673ad1f0c121d7e08647496bf405595d491290afd415bbe')

build() {
  cd "$_name-$pkgver"
  make -j1 -C tools/fiptool HOSTCCFLAGS="$CFLAGS" HOSTLDFLAGS="$LDFLAGS" BUILD_PLAT="$srcdir/build-fiptool" all
  mkdir -p "$srcdir/openssl-3"
  ln -sfn /usr/include/openssl-3 "$srcdir/openssl-3/include"
  ln -sfn /usr/lib/openssl-3 "$srcdir/openssl-3/lib"
  make -j1 -C tools/cert_create HOSTCCFLAGS="$CFLAGS" HOSTLDFLAGS="$LDFLAGS" BUILD_PLAT="$srcdir/build-cert_create" OPENSSL_DIR="$srcdir/openssl-3" PLAT=fvp all
  make -j1 -C tools/encrypt_fw HOSTCCFLAGS="$CFLAGS" HOSTLDFLAGS="$LDFLAGS" BUILD_PLAT="$srcdir/build-encrypt_fw" all
}

package() {
  cd "$_name-$pkgver"
  install -Dm755 "$srcdir/build-fiptool/tools/fiptool/fiptool" "$pkgdir/usr/bin/fiptool"
  install -Dm755 "$srcdir/build-cert_create/tools/cert_create/cert_create" "$pkgdir/usr/bin/cert_create"
  install -Dm755 "$srcdir/build-encrypt_fw/tools/encrypt_fw/encrypt_fw" "$pkgdir/usr/bin/encrypt_fw"
  install -Dm644 docs/license.rst "$pkgdir/usr/share/licenses/$pkgname/license.rst"
}
