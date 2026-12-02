# Maintainer: Alireza S.N. <alireza6677 at gmail dot com>

pkgname=nautilus-iec-units
pkgver=1.0.0
pkgrel=1
pkgdesc='Nautilus extension that shows file sizes in IEC units (KiB, MiB, GiB)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheWeirdDev/nautilus-iec-units'
license=('GPL-3.0-or-later')
depends=('glib2>=2.80' 'glibc' 'libgcc' 'nautilus')
makedepends=('meson' 'libnautilus-extension')
checkdepends=('python')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('a32fb48b0ebb720c37c6ecd8c39b386acafe6fedb500b9163b86815f831151b3')

build() {
  arch-meson "$pkgname-$pkgver" build -Dinstall_mode=system
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
  install -Dm644 "$pkgname-$pkgver/README.md" -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
