# Maintainer: executter <executter at hotmail dot com>
# Co-Maintainer: mhaquila

pkgname=ocsinventory-agent3
pkgver=3.0.0
pkgrel=1
pkgdesc="Hardware and software inventory agent for OCS Inventory server 3.x"
arch=('x86_64')
url="https://github.com/OCSInventory-NG/OCSInventory-Agent-Rework"
license=('GPL-3.0-or-later' 'GPL-3.0-only')
depends=('bash' 'ca-certificates' 'coreutils' 'dmidecode' 'glibc'
         'inetutils' 'iproute2' 'systemd' 'tar' 'util-linux' 'which')
makedepends=('dart')
optdepends=('cups: printer inventory'
            'libdisplay-info: monitor inventory'
            'libvirt: libvirt virtual machine inventory'
            'pciutils: controller, sound and video card inventory'
            'python: process, cron and uptime inventory (Extended template)'
            'smartmontools: disk model, firmware and serial numbers'
            'sudo: per-user VM, firewall and TeamViewer inventory'
            'teamviewer: TeamViewer ID inventory (Extended template)'
            'upower: battery inventory'
            'usbutils: USB device inventory'
            'virtualbox: VirtualBox virtual machine inventory')
options=('!strip' '!debug')
install=$pkgname.install
backup=('etc/ocsinventory-agent/config.json')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz"
        'config.json'
        'linux-arch-template.json'
        'linux-arch-extended-template.json')
sha256sums=('704d641fc523902f88c05aa665e68d614cf5a3a26ce1f69e5fd3610fc4725365'
            '3d1a7939a86f46a01efc14de561371ca63ad5228256585c37139b0032f603027'
            'ef12e53db6c4677e365cf4ac89b8b3b75ace9cd4378a43effd2311654f2d1217'
            '90b5a2405f9df8d43b1bf1a34330585cd53983270e00e88731f5b9a124eeeed6')

prepare() {
  cd OCSInventory-Agent-Rework-$pkgver

  sed -i '/^PIDFile=/d' setup/linux/ocsinventory-agent.service

  export PUB_CACHE="$srcdir/pub-cache"
  dart --suppress-analytics pub get
}

build() {
  cd OCSInventory-Agent-Rework-$pkgver

  export PUB_CACHE="$srcdir/pub-cache"
  dart --suppress-analytics compile exe -DAPP_VERSION=$pkgver \
    -o ocsinventory-cli lib/app/app.dart
}

package() {
  install -Dm600 config.json "$pkgdir/etc/ocsinventory-agent/config.json"
  install -Dm644 -t "$pkgdir/usr/share/ocsinventory-agent3" \
    linux-arch-template.json linux-arch-extended-template.json

  cd OCSInventory-Agent-Rework-$pkgver
  install -Dm755 ocsinventory-cli "$pkgdir/usr/bin/ocsinventory-cli"
  install -Dm644 setup/linux/ocsinventory-agent.service \
    "$pkgdir/usr/lib/systemd/system/ocsinventory-agent3.service"
}
