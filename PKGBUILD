# Maintainer: 9M2PJU <9m2pju@gmail.com>
# Contributor: alpwrk <x@alpwrk.cc>
#
# Epoch 1: this package switched from the Python/GTK3 app (thuutien/rufix,
# last version 0.3.1.r1) to the Rust/GPUI rewrite (LarpEnterprises/rufix).
# The epoch lets pacman treat the new package as an upgrade.

pkgname=rufix-git
pkgver=0.3.0.r14.gebbc678
pkgrel=1
epoch=1
pkgdesc="Rufus-style bootable Windows USB creator with built-in unattended setup (CLI and GPUI app) - git version"
arch=('x86_64')
url="https://github.com/LarpEnterprises/rufix"
license=('MIT')
depends=('glibc'
         'gcc-libs'
         'libxcb'
         'libxkbcommon'
         'libxkbcommon-x11'
         'libx11'
         'wayland'
         'vulkan-icd-loader'
         'fontconfig'
         'freetype2'
         'util-linux'
         'dosfstools'
         'e2fsprogs'
         'exfatprogs'
         'ntfs-3g'
         'parted'
         'systemd'
         'polkit'
         '7zip')
makedepends=('git'
             'rust'
             'pkgconf'
             'libxcb'
             'libxkbcommon'
             'libxkbcommon-x11'
             'wayland'
             'fontconfig'
             'freetype2'
             'openssl'
             'zstd'
             'alsa-lib'
             'glib2')
optdepends=('wimlib: split install.wim images larger than 4 GiB for FAT32'
            'cdrtools: mkisofs for BIOS boot of Linux ISOs'
            'syslinux: BIOS boot of Linux ISOs'
            'grub: BIOS boot of Linux ISOs'
            'ms-sys: BIOS boot code for MBR Windows sticks'
            'curl: download UEFI:NTFS and boot files on demand'
            'udisks2: remount the drive after writing so it shows in the file manager')
provides=('rufix')
conflicts=('rufix')
source=("$pkgname::git+https://github.com/LarpEnterprises/rufix.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  git describe --long --tags --match 'v*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$pkgname"
  cargo build --release --locked --workspace
}

package() {
  cd "$pkgname"

  install -Dm755 target/release/rufix "$pkgdir/usr/bin/rufix"
  install -Dm755 target/release/rufix-gui "$pkgdir/usr/bin/rufix-gui"

  install -Dm644 packaging/appimage/rufix.desktop \
    "$pkgdir/usr/share/applications/rufix.desktop"

  for size in 32 48 64 128 256 512; do
    install -Dm644 "packaging/appimage/icons/rufix-$size.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/rufix.png"
  done
}
