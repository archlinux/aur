# Maintainer: spectroman <spectroman at spectronet dot org>
#
# rpicard-bin: the release tarball built by RPicard's CI, from its
# website's download library (each file checked against its published
# SHA-256 there). Updated by RPicard's tag pipeline: "aur:check" sets
# pkgver and sha256sums (packaging/aur/update.sh), builds and tries the
# package in Arch Linux, then "aur" pushes it.

pkgname=rpicard-bin
pkgver=0.7.1
pkgrel=1
pkgdesc="Raspberry Pi SD card manager: back up, write, test, check and boot Pi SD cards in a virtual Pi"
arch=('x86_64')
url="https://rpicard.spectronet.org"
license=('AGPL-3.0-only' 'OFL-1.1')
depends=('glibc' 'libglvnd' 'libx11' 'libxcursor' 'libxrandr' 'libxinerama' 'libxi' 'libxxf86vm'
         'libxkbcommon' 'wayland' 'hicolor-icon-theme'
         'util-linux' 'polkit' 'acl' 'e2fsprogs' 'dosfstools' 'udisks2')
optdepends=('qemu-img: boot cards and images in a virtual Pi'
            'qemu-system-aarch64: virtual Pi 3, 4 and 5'
            'qemu-system-arm: virtual Pi Zero, 1 and 2'
            'xz: faster decompression when writing an OS'
            'bzip2: faster decompression when writing an OS'
            'fakeroot: write Arch Linux ARM with e2fsprogs older than 1.47.1')
provides=('rpicard')
conflicts=('rpicard')
options=('!strip' '!debug')
source=("https://rpicard.spectronet.org/downloads/v${pkgver}/rpicard-v${pkgver}-linux-amd64.tar.gz")
sha256sums=('83e25fb2c2644d88108fd3ebd7afd80ce322459ede05ad39897e8a7a40ea2c5d')

package() {
  cd "rpicard-v${pkgver}-linux-amd64"
  install -Dm755 bin/rpicard -t "${pkgdir}/usr/bin/"
  cp -r share "${pkgdir}/usr/"
  find "${pkgdir}/usr/share" -type f -exec chmod 644 {} +
  find "${pkgdir}/usr/share" -type d -exec chmod 755 {} +
}
