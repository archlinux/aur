# Maintainer: alpwrk <x at alpwrk dot cc>
pkgname=rufix-bin
pkgver=0.3.0
pkgrel=1
epoch=1
pkgdesc='Rufus-style bootable Windows USB creator with built-in unattended setup (binary)'
arch=('x86_64')
url='https://github.com/LarpEnterprises/rufix'
license=('MIT' 'GPL-2.0-or-later' 'GPL-3.0-or-later')
depends=(
  '7zip'              # 7z for ISO/WIM inspection
  'dosfstools'        # mkfs.fat
  'e2fsprogs'         # badblocks
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'polkit'            # pkexec for privileged writes
  'systemd'           # udevadm (provides udev)
  'util-linux'        # lsblk, sfdisk, wipefs, partprobe, umount
  'vulkan-icd-loader' # libvulkan for the GPUI GUI
)
optdepends=(
  'curl: download ISOs directly'
  'exfatprogs: exFAT formatting'
  'ntfs-3g: NTFS formatting (Windows default)'
  'udftools: UDF detection (udfinfo)'
  'vulkan-driver: GPU Vulkan driver for the GUI'
  'wimlib: WIM handling, CA 2023 boot files, splitting install.wim'
)
provides=('rufix')
conflicts=('rufix' 'rufix-git')
options=('!strip' '!debug')

source=("https://github.com/LarpEnterprises/rufix/releases/download/v$pkgver/rufix-$pkgver-linux-x86_64.tar.gz"
        'LICENSE'
        'LICENSE-MIT')
sha256sums=('a3a942440df30f7167150d424ec6c105cae95a6290914d94635b5afc8fdb9bb0'
            'cb3edbbc9e55554debfa2a2cd4b9f7c6cfba28237afeed575773a3c74a0498cf'
            'f9c4c77baa3828004ee54b8a4f2db2e88ed44a6237a493965bf551fac0fcb62d')

package() {
  local _src="rufix-$pkgver-linux-x86_64"

  # Binaries and bundled BIOS tools live under /usr/lib/rufix so the
  # AppImage-style sibling lookup works and /usr/bin/ms-sys etc. stay free.
  install -dm755 "$pkgdir/usr/bin" "$pkgdir/usr/lib/rufix/bin"
  install -m755 "$_src"/bin/* "$pkgdir/usr/lib/rufix/bin/"

  install -dm755 "$pkgdir/usr/lib/rufix/share"
  cp -a "$_src/share/rufix" "$pkgdir/usr/lib/rufix/share/"

  install -Dm644 "$_src/share/applications/rufix.desktop" \
    "$pkgdir/usr/share/applications/rufix.desktop"
  cp -a "$_src/share/icons" "$pkgdir/usr/share/"

  ln -s ../lib/rufix/bin/rufix "$pkgdir/usr/bin/rufix"
  ln -s ../lib/rufix/bin/rufix-gui "$pkgdir/usr/bin/rufix-gui"

  install -Dm644 "$_src/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"

  # Upstream 0.3.0 ships no LICENSE in the tarball yet.
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$_src/share/rufix/third-party/ms-sys/COPYING" \
    "$pkgdir/usr/share/licenses/$pkgname/GPL-2.0-or-later"
  install -Dm644 "$_src/share/rufix/third-party/grub/COPYING" \
    "$pkgdir/usr/share/licenses/$pkgname/GPL-3.0-or-later"
}
