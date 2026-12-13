# Maintainer: Isira Herath
#
# Experimental: AsahiLinux "fairydust" branch (DisplayPort alt mode / Thunderbolt
# work in progress) for Apple Silicon. Installs alongside linux-asahi and never
# touches the bootloader: the device trees are installed privately under
# /usr/share/linux-asahi-fairydust/<release>/dtbs and are NOT picked up by
# update-m1n1. Booting it with the fairydust device trees is a manual step.
pkgname=linux-asahi-fairydust
pkgver=7.3.8.db9cdf3dbac3
pkgrel=1
pkgdesc='Experimental fairydust Apple Silicon kernel (private DTBs, no bootloader changes)'
arch=('aarch64')
url='https://github.com/AsahiLinux/linux'
license=('GPL-2.0-only')
depends=('coreutils' 'kmod' 'mkinitcpio' 'm1n1>=1.9.9')
makedepends=('bc' 'dtc' 'libelf' 'pahole' 'cpio' 'perl' 'rustup' 'rust-bindgen' 'tar' 'xz' 'python')
optdepends=('linux-firmware: device firmware')
options=('!strip' '!debug')
backup=('etc/mkinitcpio.d/linux-asahi-fairydust.preset')
_commit=db9cdf3dbac359ab05efc0acb7e9745e076a0de5
source=("linux-${_commit}.tar.gz::https://github.com/AsahiLinux/linux/archive/${_commit}.tar.gz"
        'config')
sha256sums=('e483795e0c4a163988fb4a427a72cf7fba0cef13edbe1b5c2c1bfd7974f8d02c'
            'd05ccf29fc66b2484a11ca0494b99495d1a16eaabeda9248f08b5d56c9373fad')
_suffix="-fairydust-${_commit:0:12}-${pkgrel}"
_expected_release="7.3.8${_suffix}"
_srcname="linux-${_commit}"

prepare() {
  # Out-of-tree build; the extracted source is only touched to drop committed
  # localversion fragments, so the release below is exactly what we expect.
  mkdir -p "$srcdir/build"
  cp "$srcdir/config" "$srcdir/build/.config"
  local fragment
  for fragment in "$srcdir/$_srcname"/localversion*; do
    [[ ! -f "$fragment" ]] || rm -- "$fragment"
  done
  "$srcdir/$_srcname/scripts/config" --file "$srcdir/build/.config" --set-str LOCALVERSION "$_suffix" --disable LOCALVERSION_AUTO
  make -C "$srcdir/$_srcname" O="$srcdir/build" ARCH=arm64 LOCALVERSION= olddefconfig
  make -s -C "$srcdir/$_srcname" O="$srcdir/build" ARCH=arm64 LOCALVERSION= kernelrelease > "$srcdir/build/version"
  [[ $(<"$srcdir/build/version") == "$_expected_release" ]] || { printf '%s\n' 'Unexpected kernel release; refusing collision risk' >&2; return 1; }
}

build() {
  [[ $(<"$srcdir/build/version") == "$_expected_release" ]] || return 1
  make -C "$srcdir/$_srcname" O="$srcdir/build" ARCH=arm64 LOCALVERSION= Image modules dtbs
}

package() {
  local release modulesdir datadir
  release=$(<"$srcdir/build/version")
  [[ "$release" == "$_expected_release" ]] || { printf '%s\n' 'Unsafe kernel release' >&2; return 1; }
  modulesdir="$pkgdir/usr/lib/modules/$release"
  datadir="$pkgdir/usr/share/$pkgname/$release"
  install -Dm644 "$srcdir/build/arch/arm64/boot/Image" "$modulesdir/vmlinuz"
  printf '%s\n' "$pkgname" | install -Dm644 /dev/stdin "$modulesdir/pkgbase"
  # All writes staged; defer dependency indexes to pacman's standard depmod hook.
  make -C "$srcdir/$_srcname" O="$srcdir/build" ARCH=arm64 LOCALVERSION= INSTALL_MOD_PATH="$pkgdir/usr" INSTALL_MOD_STRIP=1 DEPMOD=true modules_install
  rm -f -- "$modulesdir/build" "$modulesdir/source"
  # NOT modules/<release>/dtbs: that triggers update-m1n1 and replaces boot.bin.
  install -d "$datadir/dtbs"
  install -m644 "$srcdir/build"/arch/arm64/boot/dts/apple/*.dtb "$datadir/dtbs/"
  install -m644 "$srcdir/build/.config" "$datadir/config"
  install -m644 "$srcdir/build/System.map" "$datadir/System.map"
  printf 'commit=%s\ninput_config_sha256=%s\nrelease=%s\n' "$_commit" "${sha256sums[1]}" "$release" > "$datadir/provenance"
  # mkinitcpio owns only this package's kernel copy/initramfs; never grub or m1n1.
  install -d "$pkgdir/etc/mkinitcpio.d"
  printf '%s\n' \
    "ALL_kver=\"/boot/vmlinuz-$pkgname\"" \
    "PRESETS=('default')" \
    "default_image=\"/boot/initramfs-$pkgname.img\"" \
    > "$pkgdir/etc/mkinitcpio.d/$pkgname.preset"
}
