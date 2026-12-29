# Maintainer: Colin Keenan <colinnkeenan at gmail dot com>

pkgname=winapps-libvirt-vm
pkgver=1.0.0
pkgrel=2
pkgdesc="Creates the Windows 11 libvirt/KVM virtual machine for WinApps, unattended"
arch=(any)
url="https://github.com/winapps-org/winapps/blob/main/docs/libvirt.md"
license=(GPL-3.0-or-later)
# The WinApps guide says to install virt-manager. On Arch that brings libvirt
# but nothing to run a virtual machine with; the rest of this list is what the
# guide's virtual machine turned out to need on a fresh installation.
depends=(
  acl             # setfacl: lets the emulator reach an ISO in your home folder
  bash
  coreutils
  dnsmasq         # libvirt's 'default' network does not start without it
  edk2-ovmf       # UEFI firmware with Secure Boot, which Windows 11 requires
  gawk
  glibc           # iconv
  grep
  iptables        # libvirt's firewall rules where ufw is active
  libisoburn      # xorriso, for the answer-file ISO
  libvirt
  nftables        # libvirt's firewall rules everywhere else
  qemu-desktop    # QEMU for x86_64 with its SPICE and VirtIO display parts
  sed
  swtpm           # TPM 2.0, which Windows 11 requires
  systemd
  util-linux      # blkid, lscpu
  virt-install
  virt-manager    # shows the virtual machine's screen; the guide's own tool
  virtio-win      # AUR: the VirtIO driver ISO
  winapps         # the files of WinApps' oem folder
)
install=$pkgname.install
source=(
  winapps-libvirt-vm
  autounattend.xml
  firstlogon.ps1
  README.md
)
sha256sums=('371a19770c3a844989d43f2bcd52397b4e9dfb59fc15be0d374c7ef2083574f8'
            '2177703b938411d2cbb573095c0fa54f3ee83d4806b7173f7bffcab56544fbd3'
            '9f2963a24503d4eec7b5e49d40434c4e5369b6d68bb740d5bbd12cd71f47675b'
            '9b5e74c3fcc7d19cbb4a4837de35bacc8acd6080cb859b3f9b4ac3e799b6e987')

package() {
  install -Dm755 winapps-libvirt-vm -t "$pkgdir/usr/bin/"
  install -Dm644 autounattend.xml firstlogon.ps1 -t "$pkgdir/usr/share/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
