# Maintainer: Chris <goabonga@pm.me>

pkgname=monitor-gpd
pkgver=0.1.0
pkgrel=1
pkgdesc='Terminal dashboard of the CPU, memory, network, disks, sensors, GPU and battery'
arch=('x86_64')
url='https://github.com/goabonga/monitor-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'systemd-libs' 'glibc' 'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11')
checkdepends=('python')
optdepends=('logs-gpd: open the logs from the dashboard'
            'network-gpd: open the network view from the dashboard'
            'tasks-gpd: open the processes from the dashboard'
            'ttf-nerd-fonts-symbols: icons of the interface')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('db2c9f5c5428f9513553335e144ddef54e3bfe3422d8a28db9507a40c58aadd5')

build() {
  cd "$pkgname-$pkgver"
  # WERROR=: a newer compiler must not fail the package on a warning.
  make WERROR= PREFIX=/usr all
}

check() {
  cd "$pkgname-$pkgver"
  # The sanitizers are a development option of upstream.
  make WERROR= SANITIZE= test
}

package() {
  cd "$pkgname-$pkgver"
  make WERROR= install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 examples/config.toml -t "$pkgdir/usr/share/doc/$pkgname/examples/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
