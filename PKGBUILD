# Maintainer: WeeXnes <weexnes@weexnes.dev>
# Source of truth for the AUR package; CI copies this folder into the AUR repo on every release.

pkgname=monarch-daemon
pkgver=3.2.0
pkgrel=1
pkgdesc="Monarch daemon: telemetry, VMs, services, storage, logs and terminal for the Monarch panel over an outbound tunnel"
arch=('x86_64')
url="https://code.weexnes.dev/monarch/daemon"
license=('GPL3')
depends=('glibc' 'zlib' 'util-linux' 'iproute2')
makedepends=('dotnet-sdk' 'git')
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
provides=('monarch-daemon' 'controlcenter-daemon')
# Monarch.daemon is ControlCenter.Daemon renamed: it replaces the old package and moves its enrollment.
replaces=('controlcenter-daemon')
conflicts=('monarch-daemon-git' 'controlcenter-daemon')
options=('!strip')
install=monarch-daemon.install
source=("monarch-daemon::git+https://code.weexnes.dev/monarch/daemon.git#tag=${pkgver}"
        "monarch-daemon.service")
sha256sums=('SKIP'
            'SKIP')

build() {
  cd "$srcdir/monarch-daemon"
  dotnet publish Monarch.Daemon.csproj -c Release -r linux-x64 --self-contained true -p:PublishSingleFile=true -p:EnableCompressionInSingleFile=true -o "$srcdir/output"
}

package() {
  install -d "$pkgdir/opt/monarch-daemon"
  cp -r "$srcdir/output/"* "$pkgdir/opt/monarch-daemon/"
  chmod +x "$pkgdir/opt/monarch-daemon/Monarch.Daemon"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/monarch-daemon/Monarch.Daemon "$pkgdir/usr/bin/monarch-daemon"

  install -Dm644 "$srcdir/monarch-daemon.service" "$pkgdir/usr/lib/systemd/system/monarch-daemon.service"
}
