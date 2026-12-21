# Maintainer: Fabio Sussarellu <sussarellu.fabio@gmail.com>

pkgname=linux-aarch64-btf-bin
pkgver=7.4
pkgrel=1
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
source=("https://gitlab.com/api/v4/projects/90135686/packages/generic/linux-aarch64-btf/v7.4-1/linux-aarch64-btf-7.4-1-aarch64.pkg.tar.zst"
        "https://gitlab.com/api/v4/projects/90135686/packages/generic/linux-aarch64-btf/v7.4-1/linux-aarch64-btf-headers-7.4-1-aarch64.pkg.tar.zst")
noextract=("linux-aarch64-btf-7.4-1-aarch64.pkg.tar.zst"
           "linux-aarch64-btf-headers-7.4-1-aarch64.pkg.tar.zst")
# Checksums of the release assets above (copied from the release's sha256sums.txt).
sha256sums=('e824ca298825955cabcebbd5e00320a108b6fbd70ac3e346045ffabd23c954f8'
            '09b333f3e0e2fd1ecb60feb2ccca0bb7f800b2ae7a47986fc7edb8c713a32c1a')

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
