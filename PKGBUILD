# SPDX-License-Identifier: GPL-3.0-or-later
# Maintainer: Wunder Wungiel <WunderWungiel@users.noreply.github.com>
pkgname=brother-j470
pkgver=0.2.1
pkgrel=1
pkgdesc='Printer application for the Brother MFC-J470DW: native printing, eSCL scanning and scan buttons'
arch=('x86_64')
url='https://github.com/WunderWungiel/brother-j470-printer-app'
license=('GPL-3.0-or-later')
depends=('glibc' 'pappl' 'cups' 'pam' 'avahi' 'libjpeg-turbo' 'libpng' 'libxml2')
makedepends=('meson' 'python')
checkdepends=('curl')
optdepends=("nss-mdns: resolve the printer's .local name (needed in practice)"
            'sane-airscan: scan from desktop apps'
            'simple-scan: desktop scanning app')
install=brother-j470.install
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('25aab9da7f4338bc3043ab796143cae87644f980ae25c1cca3d35d1827fbfc47')

build() {
  arch-meson "$pkgname-$pkgver" build \
    -Dwerror=false \
    -Dsystemd_user_unit_dir=/usr/lib/systemd/user
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
