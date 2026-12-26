# Maintainer: Fabio Sussarellu <sussarellu.fabio@gmail.com>

pkgname=linux-aarch64-btf-bin
pkgver=7.4
pkgrel=4.1
pkgdesc="Prebuilt Linux kernel and modules with BTF and the mainline RK3588 media stack - AArch64 multi-platform"
arch=('aarch64')
url="https://gitlab.com/eathtespagheti/linux-aarch64-btf"
license=('GPL-2.0-only')
depends=('coreutils' 'kmod' 'mkinitcpio>=0.7')
optdepends=(
  'firmware-raspberrypi: WiFi and Bluetooth firmware for Raspberry Pi'
  'linux-firmware: firmware images needed for some devices'
  'raspberry-pi5-armstub: NEEDED to boot RPi5 with linux-aarch64 mainline kernel'
  'wireless-regdb: to set the correct wireless channels of your country'
)
provides=("linux=${pkgver}" "linux-headers=${pkgver}" "KSMBD-MODULE" "WIREGUARD-MODULE")
conflicts=('linux' 'linux-aarch64-btf' 'linux-headers')
options=('!strip')
install=linux-aarch64-btf.install

# One package carries the kernel and the headers build tree (design D3), so the
# release publishes two archives and both are unpacked below.
source=("https://gitlab.com/api/v4/projects/90135686/packages/generic/linux-aarch64-btf/v7.4-4.1/linux-aarch64-btf-7.4-4.1-aarch64.pkg.tar.zst"
        "https://gitlab.com/api/v4/projects/90135686/packages/generic/linux-aarch64-btf/v7.4-4.1/linux-aarch64-btf-headers-7.4-4.1-aarch64.pkg.tar.zst")
noextract=("linux-aarch64-btf-7.4-4.1-aarch64.pkg.tar.zst"
           "linux-aarch64-btf-headers-7.4-4.1-aarch64.pkg.tar.zst")
# Checksums of the release assets above (copied from the release's sha256sums.txt).
sha256sums=('3361e2a3d238013749bb736fd17ac01a1dfe5a519565ca635e229164d5485738'
            '7b0fbbeb5ee29e08b4e95bd0e217dcb496851a4f50f5446afa8d84064ed7459d')

package() {
  local archive
  for archive in "${srcdir}"/*.pkg.tar.zst; do
    # The payload carries the files; package metadata is ours, not theirs.
    bsdtar -xf "$archive" -C "$pkgdir" \
      --exclude='.PKGINFO' \
      --exclude='.MTREE' \
      --exclude='.INSTALL'
  done
}
