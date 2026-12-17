# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=ltp
pkgver=20260930
pkgrel=1
pkgdesc="Linux Test Project: tests for the reliability, robustness and stability of the Linux kernel"
arch=('x86_64' 'aarch64')
url="https://linux-test-project.readthedocs.io/"
license=('GPL-2.0-or-later')
depends=('bash' 'python' 'acl' 'libaio' 'libcap' 'keyutils' 'numactl' 'libmnl' 'libtirpc' 'openssl')
makedepends=('linux-api-headers' 'pkgconf' 'bison' 'flex')
optdepends=('kirk: run LTP test suites from /usr/bin (LTP also ships its own copy in /opt/ltp)'
            'perl: a few test scripts')
options=('!lto')
source=("https://github.com/linux-test-project/ltp/releases/download/$pkgver/ltp-full-$pkgver.tar.xz")
sha256sums=('b9837481134fa6eabce91c2fba57d96695f81360468f83e11e6982584ad4d29d')

build() {
  cd "ltp-full-$pkgver"
  ./configure --prefix=/opt/ltp
  make
}

package() {
  cd "ltp-full-$pkgver"
  make DESTDIR="$pkgdir" install
  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
}
