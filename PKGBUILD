# Maintainer: Aleks Man <aleksman4o at gmail dot com>
# Contributor: AndyRTR <andyrtr at archlinux dot org>
# Contributor: Christian Rebischke <chris dot rebischke at archlinux dot org>
# Contributor: Levente Polyak <anthraxx at archlinux dot org>

pkgname=owd
pkgver=3.12.r14.g89e84190
pkgrel=1
pkgdesc="Open Wireless Daemon, an iwd-compatible fork"
arch=(x86_64)
url="https://github.com/open-wireless-daemon/owd"
license=(LGPL-2.1-or-later)
depends=(ell glibc libgcc readline libreadline.so)
makedepends=(dbus python-docutils systemd)
checkdepends=(openssl)
optdepends=('qrencode: display a QR code during DPP provisioning')
provides=("iwd=$pkgver")
conflicts=(iwd owd-git)
options=(!lto)

# Update only after reviewing the diff against the previous snapshot.
_commit=89e841908883c939692c4dcf62e9c40bf71f34d4
# The snapshot needs two private headers even when linking against system ELL.
_ellver=0.83
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz"
        "https://www.kernel.org/pub/linux/libs/ell/ell-$_ellver.tar.xz"
        0001-use-network-group-for-unprivileged-access.diff)
sha256sums=('b27a6b4cfae29b0ba0001e734b20ef73339fb858fa9a9a1dc2388de073566570'
            '39a562f5ab2768e69da1ffbb1f98a8eb3483baffc7d2ef6adc3705e4fd4e53fb'
            'd5fb4fb864b7a0632117aa2039df535ab5c1d024ae618a1f09e34dfab8ee0cc7')

prepare() {
  cd "$pkgname-$_commit"
  install -Dm644 ../ell-$_ellver/ell/{useful,asn1-private}.h -t ell
  patch -Np1 -i ../0001-use-network-group-for-unprivileged-access.diff
  autoreconf -vfi
}

build() {
  cd "$pkgname-$_commit"
  dbus-run-session ./configure \
    --prefix=/usr \
    --sysconfdir=/etc \
    --localstatedir=/var \
    --libexecdir=/usr/lib/iwd \
    --enable-external-ell \
    --enable-wired \
    --enable-ofono \
    --enable-hwsim \
    --disable-tools
  make
}

check() {
  cd "$pkgname-$_commit"
  # Both test certificates use the same OpenSSL serial file.
  make -j1 unit/cert-server.pem unit/cert-client.pem
  make check
}

package() {
  cd "$pkgname-$_commit"
  make DESTDIR="$pkgdir" install
  install -Dm644 README -t "$pkgdir/usr/share/doc/$pkgname"
}
