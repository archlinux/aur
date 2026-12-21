# Maintainer: Stephano Cetola <stephano@cetola.net>

pkgbase=linux-mnt-reform-bin
pkgname=('linux-mnt-reform-bin' 'linux-mnt-reform-bin-headers')
pkgver=7.3.10.reform1
pkgrel=2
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
  'mnt-reform-display.conf'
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
  '1ece7d785fa766c830a99d6425add2709a88616d3043aa6db4705d76ce7dd08a'
  '24e36fc74f7aa27fe699e5eac923c14ae80c7bc85038cfab3d8cd93148d7cb3e'
  'eb8f8a4ca1dd8de8cea8a147dccdc8d5eb04480eabe0ebed52543f960cf1d05d'
  'b363a1773b49d81b8d333eb842b11e34ed3478bf36157d0a84de161668a71a23'
)
sha256sums_aarch64=(
  '0915799cf8428db81fda5446af495f7051a7ea4a5727ce79eefebef311be4a3b'
  'a5271cc45e3bed09cef90e9db6279c8f73aa8d1607f3813bfb4935336bb3fdd9'
)
sha256sums_x86_64=(
  '7d849a17d81bdc1bb2047212b80af879f844cf65fc271f0696a9747ddad1c8bb'
  'fad8f52ab08baabd3bdc457e1fbdbfe5616142f09ba8ae98b7ed8e23b129da85'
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

  if [[ "${CARCH}" == aarch64 ]]; then
    install -Dm644 "$srcdir/mnt-reform-display.conf" \
      "$pkgdir/usr/lib/dracut/dracut.conf.d/40-mnt-display.conf"
  fi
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
