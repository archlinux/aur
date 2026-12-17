# Maintainer: Stephano Cetola <stephano@cetola.net>

pkgbase=linux-mnt-reform-bin
pkgname=('linux-mnt-reform-bin' 'linux-mnt-reform-bin-headers')
pkgver=7.3.9.reform2
pkgrel=1
_base_kernel_version="${pkgver%%.reform*}"
# The kernel always reports three numbers: 7.4 is 7.4.0.
_kernbase="${_base_kernel_version}"
[[ "$_kernbase" == *.*.* ]] || _kernbase+=".0"
_kernver="${_kernbase}-reform${pkgver##*.reform}"
arch=('aarch64' 'x86_64' 'riscv64')
url="https://github.com/cetola/mnt-build"
license=('GPL-2.0-only')
options=(!strip !docs !emptydirs)
source=(
  'extlinux.conf.example'
  'linux-mnt-reform-bin.install'
  'mnt-reform-initramfs.hook'
  'mnt-reform-initramfs.sh'
)
source_aarch64=(
  "https://github.com/cetola/mnt-build/releases/download/${pkgver}-aarch64/kernel-${pkgver}-aarch64.tar.gz"
  "https://github.com/cetola/mnt-build/releases/download/${pkgver}-aarch64/headers-${pkgver}-aarch64.tar.gz"
)
source_x86_64=(
  "https://github.com/cetola/mnt-build/releases/download/${pkgver}-x86_64/kernel-${pkgver}-x86_64.tar.gz"
  "https://github.com/cetola/mnt-build/releases/download/${pkgver}-x86_64/headers-${pkgver}-x86_64.tar.gz"
)
source_riscv64=(
  "https://github.com/cetola/mnt-build/releases/download/${pkgver}-riscv64/kernel-${pkgver}-riscv64.tar.gz"
  "https://github.com/cetola/mnt-build/releases/download/${pkgver}-riscv64/headers-${pkgver}-riscv64.tar.gz"
)
sha256sums=(
  '19f4c4f1606daa548e5b8b9f007f76f11b57a205f6fb8217540858eafe132ee7'
  'e67292e80ff9e96de895d59470394956ae7d438ec1f9cb5520c99b083906dba7'
  '24e36fc74f7aa27fe699e5eac923c14ae80c7bc85038cfab3d8cd93148d7cb3e'
  'b0e161c6a6194d6b7764785c643ec6d0d5c220a01ab5d469727b47fe36dd564d'
)
sha256sums_aarch64=(
  'c915b85beacd6047da5d2505790512d24146130d89ee2c569118dd1e73cb7dfa'
  'a135dd254d8847a8445764eb42469f56113663e1f80c0c7c824b11433f17deaf'
)
sha256sums_x86_64=(
  '2b0520f345e06946bc90d3effb431c6eed344d3235af46e2d7e83879eb763c50'
  'ed909d1e3fe932861f40683282bfcdb5bdece6313cc9bfbeac4b968706a29ec1'
)
sha256sums_riscv64=(
  '0000000000000000000000000000000000000000000000000000000000000000'
  '0000000000000000000000000000000000000000000000000000000000000000'
)

build() {
  :
}

package_linux-mnt-reform-bin() {
  pkgdesc="Linux kernel for MNT Reform"
  depends=('coreutils' 'dracut' 'kmod' 'cpio')
  optdepends=('linux-mnt-reform-bin-headers: for building modules')
  provides=("linux=${_base_kernel_version}")
  conflicts=('linux')
  install='linux-mnt-reform-bin.install'

  cd "$srcdir"

  install -dm755 "$pkgdir/usr/lib/modules/${_kernver}"
  cp -r "lib/modules/${_kernver}"/* "$pkgdir/usr/lib/modules/${_kernver}/"

  case "${CARCH}" in
    aarch64|riscv64)
      local _karch=arm64
      [[ "${CARCH}" == riscv64 ]] && _karch=riscv
      install -Dm644 "arch/${_karch}/boot/Image" \
        "$pkgdir/boot/Image-linux-mnt-reform"

      install -dm755 "$pkgdir/boot/dtbs"
      for dtb in *.dtb; do
        [[ -f "$dtb" ]] || continue
        install -Dm644 "$dtb" "$pkgdir/boot/dtbs/$dtb"
      done

      install -Dm644 "$srcdir/extlinux.conf.example" \
        "$pkgdir/usr/share/doc/linux-mnt-reform-bin/extlinux.conf.example"
      sed -i "s/mnt-reform-arm64/mnt-reform-${_karch}/" \
        "$pkgdir/usr/share/doc/linux-mnt-reform-bin/extlinux.conf.example"
      ;;
    x86_64)
      install -Dm644 'arch/x86/boot/bzImage' \
        "$pkgdir/boot/vmlinuz-linux-mnt-reform"
      ;;
    *)
      echo "Unsupported architecture: ${CARCH}" >&2
      return 1
      ;;
  esac

  install -Dm644 "$srcdir/mnt-reform-initramfs.hook" \
    "$pkgdir/usr/share/libalpm/hooks/mnt-reform-initramfs.hook"

  install -Dm755 "$srcdir/mnt-reform-initramfs.sh" \
    "$pkgdir/usr/lib/linux-mnt-reform-bin/mnt-reform-initramfs.sh"
}

package_linux-mnt-reform-bin-headers() {
  pkgdesc='Header files and scripts for building modules for linux-mnt-reform-bin kernel'
  depends=('perl' "linux-mnt-reform-bin=${pkgver}-${pkgrel}")
  provides=("linux-headers=${_base_kernel_version}")
  conflicts=('linux-mnt-reform-headers')

  cd "$srcdir/linux-${pkgver}"

  install -dm755 "$pkgdir/usr/lib/modules/${_kernver}/build"
  echo 'Installing pre-prepared kernel headers...'
  cp -a . "$pkgdir/usr/lib/modules/${_kernver}/build"
}
