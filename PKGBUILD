# Maintainer: Storey Redshaw <19918354+sagaciouszu@users.noreply.github.com>
pkgname=mz-nf610-dkms
pkgver=0.1.1
pkgrel=1
pkgdesc="Linux drivers and userspace tools for the Sony MZ-NF610 NetMD recorder (DKMS kernel modules + netmd-ctl)"
arch=('x86_64' 'aarch64')
url="https://github.com/sagaciouszu/mz-nf610-driver"
license=('GPL-2.0-only')
depends=('dkms' 'libusb' 'libgcrypt')
makedepends=('gcc' 'make' 'pkgconf')
backup=('etc/udev/rules.d/99-netmd.rules')
source=("$pkgname-$pkgver.tar.gz::https://github.com/sagaciouszu/mz-nf610-driver/releases/download/v$pkgver/mz-nf610-driver-$pkgver.tar.gz")
sha256sums=('a05d251d425ff02d046687590b68c8941fed1e4607dc8b84e46180427ad15e38')

package() {
  cd "$srcdir/mz-nf610-driver-$pkgver"

  # Userspace: libnetmd-core + netmd-ctl
  # makepkg CFLAGS override the Makefile's ?= default, which carries -fPIC
  # needed to link libnetmd-core.so; add it back explicitly.
  export CFLAGS="${CFLAGS} -fPIC"
  make -C userspace/libnetmd-core
  make -C userspace/libnetmd-core install DESTDIR="$pkgdir"
  make -C userspace/netmd-ctl
  install -Dm755 userspace/netmd-ctl/netmd-ctl "$pkgdir/usr/bin/netmd-ctl"
  install -Dm644 include/netmd_uapi.h "$pkgdir/usr/include/netmd_uapi.h"

  # udev rules, license, docs
  install -Dm644 udev/99-netmd.rules "$pkgdir/etc/udev/rules.d/99-netmd.rules"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

  # DKMS kernel modules (netmd-raw, netmd-sysfs); sync dkms.conf version with pkgver
  for module in netmd-raw netmd-sysfs; do
    install -d "$pkgdir/usr/src/$module-$pkgver"
    cp -r kernel/$module/* "$pkgdir/usr/src/$module-$pkgver/"
    sed -i "s/^PACKAGE_VERSION=.*/PACKAGE_VERSION=\"$pkgver\"/" "$pkgdir/usr/src/$module-$pkgver/dkms.conf"
  done
}