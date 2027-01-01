# Maintainer: Chris <goabonga@pm.me>

pkgname=sdr-gpd
pkgver=0.2.0
pkgrel=1
pkgdesc='Terminal receiver for RTL-SDR and bladeRF radios: a daemon that detects, tunes and captures, and its client'
arch=('x86_64')
url='https://github.com/goabonga/sdr-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'rtl-sdr' 'bladerf' 'systemd-libs' 'glibc'
         'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11')
checkdepends=('python')
optdepends=('ttf-nerd-fonts-symbols: Powerline glyphs of the tab and status bars')
options=('!debug')
install=sdr-gpd.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('54959f0a5fe3ee168b72e0ca63bf83e70ce335d9799bfe9511ce7627b4b42828')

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
  # Installs the programs, the unit, the system user, the udev rules, the
  # manual pages, the example configuration and the license.
  make WERROR= install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
