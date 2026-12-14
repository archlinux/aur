# Maintainer: maci
# xnulinux runs XNU as a loadable module inside arm64 Linux. fki.ko and xnu.ko come from xnulinux-dkms and are rebuilt
# on kernel updates; the boot script falls back to a build in the tree when DKMS has none. Run the service as root:
# the tree under /opt/xnulinux is root-owned and the boot script writes the modules into it.
pkgbase=xnulinux
pkgname=(xnulinux xnulinux-dkms)
pkgver=2026.12.6
pkgrel=1
pkgdesc='XNU as a loadable kernel module inside arm64 Linux (macOS personality)'
arch=(aarch64)
url='https://github.com/AFK-surf/xnulinux'
license=(GPL-2.0-only GPL-2.0-or-later APSL-2.0 BSD-2-Clause-Patent MIT)
depends=(
  bash
  iproute2
  iptables
  kmod
  libdrm
  pkgconf
  python
  sudo
  systemd
  util-linux
  virglrenderer
  xnulinux-dkms
)
makedepends=(pkgconf)
optdepends=(
  'dnsmasq: DHCP and DNS for the hosted system on xnu0'
  'ethtool: turn off hardware GRO on the uplink'
  'lzfse: unpack an LZFSE kernelcache when linking Apple kexts'
  'dmidecode: memory type and vendor shown in System Information'
)
source=(
  "https://github.com/AFK-surf/xnulinux/archive/refs/tags/v$pkgver.tar.gz"
  "https://github.com/AFK-surf/xnulinux/releases/download/v$pkgver/apple-kc-kit.tar.gz"
  'dkms-modules.patch'
)
sha256sums=('7e643eb9973133d64d66b89746a549aefc9df3465b0681dae6ba5039aab27346'
            '9387c5872a0f90b9a3a1fa70a0a7b96e1b36bfe9cee8c16224cfb0a727596660'
            '26b7610199dfdd55c430ad3f9dada2e8093a0fa220b0816c95c6e5b58b589dff')

prepare() {
  cd "$pkgbase-$pkgver"
  patch -Np1 -i "$srcdir/dkms-modules.patch"
}

build() {
  cd "$pkgbase-$pkgver"
  make -C gpu/xnu-drm
}

package_xnulinux() {
  depends+=(gcc make)
  optdepends+=('linux-aarch64-headers: build the modules in the tree when DKMS has none')

  cd "$pkgbase-$pkgver"

  install -d "$pkgdir/opt/xnulinux" "$pkgdir/usr/lib/firmware/xnu" "$pkgdir/usr/share/licenses/xnulinux"
  cp -a . "$pkgdir/opt/xnulinux/"
  # the released kernel kit: kernel.macho, the kexts and kc-free.bin, built from source by upstream
  cp -a "$srcdir/apple-kc-kit" "$pkgdir/opt/xnulinux/kit"
  ln -s /opt/xnulinux/kit/kc-free.bin "$pkgdir/usr/lib/firmware/xnu/kc-free.bin"
  ln -s /opt/xnulinux/kit/kernel.macho "$pkgdir/usr/lib/firmware/xnu/kernel.macho"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/xnulinux/LICENSE"
  cp -a LICENSES "$pkgdir/usr/share/licenses/xnulinux/"
}

package_xnulinux-dkms() {
  pkgdesc='xnulinux kernel modules (fki.ko and xnu.ko) built by DKMS'
  depends=(dkms gcc make)
  optdepends=('linux-aarch64-headers: headers for the kernel the modules build against')

  cd "$pkgbase-$pkgver"
  local src="$pkgdir/usr/src/xnulinux-$pkgver"

  install -d "$src"
  cp -a fki-ko xnu-ko xnu-patches "$src/"
  {
    printf 'PACKAGE_NAME="xnulinux"\nPACKAGE_VERSION="%s"\n' "$pkgver"
    cat <<'EOF'
MAKE[0]="make -s -C ${kernel_source_dir} M=${dkms_tree}/${PACKAGE_NAME}/${PACKAGE_VERSION}/build/fki-ko modules && make -s -C ${kernel_source_dir} M=${dkms_tree}/${PACKAGE_NAME}/${PACKAGE_VERSION}/build/xnu-ko KBUILD_EXTRA_SYMBOLS=${dkms_tree}/${PACKAGE_NAME}/${PACKAGE_VERSION}/build/fki-ko/Module.symvers modules"
CLEAN="make -s -C ${kernel_source_dir} M=${dkms_tree}/${PACKAGE_NAME}/${PACKAGE_VERSION}/build/fki-ko clean; make -s -C ${kernel_source_dir} M=${dkms_tree}/${PACKAGE_NAME}/${PACKAGE_VERSION}/build/xnu-ko clean"
BUILT_MODULE_NAME[0]="fki"
BUILT_MODULE_LOCATION[0]="fki-ko"
DEST_MODULE_LOCATION[0]="/updates"
BUILT_MODULE_NAME[1]="xnu"
BUILT_MODULE_LOCATION[1]="xnu-ko"
DEST_MODULE_LOCATION[1]="/updates"
AUTOINSTALL="yes"
EOF
  } > "$src/dkms.conf"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/xnulinux-dkms/LICENSE"
  cp -a LICENSES "$pkgdir/usr/share/licenses/xnulinux-dkms/"
}
