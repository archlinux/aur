# Maintainer: WeeXnes <weexnes@weexnes.dev>
# Source of truth for the AUR package; CI copies this folder into the AUR repo on every release.

pkgname=controlcenter-daemon
pkgver=2.5.6
pkgrel=1
pkgdesc="ControlCenter node daemon: telemetry, VMs, services, logs and terminal over an outbound tunnel"
arch=('x86_64')
url="https://code.weexnes.dev/ControlCenter/ControlCenter.Daemon"
license=('GPL3')
depends=('glibc' 'zlib' 'util-linux' 'iproute2')
makedepends=('dotnet-sdk')
optdepends=('libvirt: virtual machine management'
            'qemu-base: run KVM guests'
            'virt-install: clone VMs (virt-clone)'
            'osinfo-db-tools: operating system list in the VM wizard'
            'edk2-ovmf: UEFI firmware for VMs'
            'swtpm: TPM for VMs'
            'smartmontools: disk health'
            'lvm2: LVM overview'
            'docker: container management'
            'podman: container management'
            'pacman-contrib: checkupdates for safe update checks'
            'firewalld: firewall management'
            'ufw: firewall management'
            'wireguard-tools: WireGuard peer status')
provides=('controlcenter-daemon')
conflicts=('controlcenter-daemon-git')
options=('!strip')
install=controlcenter-daemon.install
source=("${pkgname}-${pkgver}.tar.gz::https://code.weexnes.dev/~downloads/projects/74/archives?revision=${pkgver}&format=tgz"
        "controlcenter-daemon.service")
sha256sums=('SKIP'
            'SKIP')

build() {
  cd "$srcdir"
  dotnet publish ControlCenter.Daemon.csproj -c Release -r linux-x64 --self-contained true -p:PublishSingleFile=true -p:EnableCompressionInSingleFile=true -o "$srcdir/output"
}

package() {
  install -d "$pkgdir/opt/controlcenter-daemon"
  cp -r "$srcdir/output/"* "$pkgdir/opt/controlcenter-daemon/"
  chmod +x "$pkgdir/opt/controlcenter-daemon/ControlCenter.Daemon"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/controlcenter-daemon/ControlCenter.Daemon "$pkgdir/usr/bin/controlcenter-daemon"

  install -Dm644 "$srcdir/controlcenter-daemon.service" "$pkgdir/usr/lib/systemd/system/controlcenter-daemon.service"
}
