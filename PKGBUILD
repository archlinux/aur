# Maintainer: clague <93119153+clague@users.noreply.github.com>
pkgname=xhci-own-dkms
pkgver=1.0.0
pkgrel=1
pkgdesc='DKMS module asserting xHCI OS ownership on AMD 1022:43f7 (fixes S3 resume USBSTS 0x401)'
arch=('any')
url='https://github.com/clague/xhci-own'
license=('GPL-2.0-only')
depends=('dkms')
makedepends=('git')
optdepends=(
  'clang: build module for clang-built kernels'
  'lld: build module for clang-built kernels'
)
provides=("xhci-own-dkms")
conflicts=('xhci-own-dkms-git')
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=('SKIP')

package() {
  local _src="${srcdir}/xhci-own"
  local _dkmsdir="/usr/src/xhci-own-${pkgver}"

  install -d "$pkgdir$_dkmsdir"
  install -m644 "$_src/xhci_own.c" "$_src/Makefile" "$_src/LICENSE" "$pkgdir$_dkmsdir/"
  install -m644 "$_src/dkms.conf" "$pkgdir$_dkmsdir/dkms.conf"
  sed -i "s/^PACKAGE_VERSION=.*/PACKAGE_VERSION=\"${pkgver}\"/" "$pkgdir$_dkmsdir/dkms.conf"

  install -Dm644 "$_src/xhci-own.conf" "$pkgdir/usr/lib/modules-load.d/xhci-own.conf"
}
