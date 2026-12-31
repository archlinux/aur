# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=ploop
pkgver=9.0.30
pkgrel=1
pkgdesc="Disk loopback block device with many features like dynamic resize, snapshots, etc."
arch=('x86_64')
# The upstream github.com/OpenVZ/ploop was removed in late 2026; this is a
# preserved mirror of it (last upstream commit d5c202b, v9.0.30).
url="https://github.com/fermino/ploop"
license=('GPL-2.0-only' 'LGPL-2.1-only')
depends=('bash' 'device-mapper' 'glibc' 'json-c' 'libutil-linux' 'libxml2' 'openssl' 'python')
makedepends=('git' 'python-setuptools')
source=("git+https://github.com/fermino/ploop.git#tag=v${pkgver}"
        'fix-static-syscalls.patch'
        'ploop.tmpfiles')
sha256sums=('SKIP'
            '5889a0b448ddc5a93a846cb651e5081ae5e7962b04deaf5c713e1c78de3662c3'
            '71fc720459e7d23e8379aaeadcc21410dfd492105c83d2aa35f57fa018477ab5')

prepare() {
  cd "$pkgname"
  git apply ../fix-static-syscalls.patch
  # Upstream builds with -Werror, which breaks on newer GCC/glibc (C23 const strchr)
  sed -i 's/ -Werror / /' Makefile.inc
}

build() {
  cd "$pkgname"
  make
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" LIBDIR=/usr/lib SBINDIR=/usr/bin USRSBINDIR=/usr/bin install
  install -Dm644 ../ploop.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/ploop.conf"
  rm -rf "$pkgdir/var"
}
