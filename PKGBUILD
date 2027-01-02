# Maintainer: Chris <goabonga@pm.me>

pkgname=network-gpd
pkgver=0.1.0
pkgrel=1
pkgdesc='Terminal monitor of the TCP and UDP connections: an eBPF tracing daemon and its client'
arch=('x86_64')
url='https://github.com/goabonga/network-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'libbpf' 'libmaxminddb' 'glibc' 'libgcc'
         'libstdc++')
makedepends=('clang' 'pkgconf' 'toml11' 'linux-api-headers')
checkdepends=('python')
optdepends=('ttf-nerd-fonts-symbols: Powerline glyphs of the tab and status bars')
options=('!debug')
install=network-gpd.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2f3f5e5fbb8814308afa8e60808e0c3f1d0b5cf32a9bc5c50649dec589b97eaa')

build() {
  cd "$pkgname-$pkgver"
  # WERROR=: a newer compiler must not fail the package on a warning.
  make WERROR= PREFIX=/usr
}

check() {
  cd "$pkgname-$pkgver"
  # The sanitizers are a development option of upstream.
  make WERROR= SANITIZE= PREFIX=/usr test
}

package() {
  cd "$pkgname-$pkgver"
  # Installs the programs, the eBPF object, the unit, the manual pages, the
  # example configuration and the license.
  make WERROR= install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
