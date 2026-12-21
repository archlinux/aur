# Maintainer: Stephano Cetola <stephano@cetola.net>
#

pkgbase=linux-mnt-reform-rc-bin
pkgname=('linux-mnt-reform-rc-bin' 'linux-mnt-reform-rc-bin-headers')
pkgver=7.4.rc7.reform1
pkgrel=2
_tagver="${pkgver/.rc/-rc}"
_base="${_tagver%%.reform*}"          # 7.4-rc5
_core="${_base%%-*}"                  # 7.4
_rc="${_base#*-}"                     # rc5
[[ "$_core" == *.*.* ]] || _core+=".0"
_kernver="${_core}-${_rc}-reform${pkgver##*.reform}"   # 7.4.0-rc5-reform1
arch=('aarch64' 'x86_64' 'riscv64')
url="https://github.com/cetola/mnt-build"
license=('GPL-2.0-only')
options=(!strip !docs !emptydirs)
source=(
  'extlinux.conf.example'
  'linux-mnt-reform-rc-bin.install'
  'mnt-reform-rc-initramfs.hook'
  'mnt-reform-rc-initramfs.sh'
  'mnt-reform-rc-extlinux'
  'mnt-reform-display.conf'
)
source_aarch64=(
  "https://github.com/cetola/mnt-build/releases/download/pre-${_tagver}-aarch64/kernel-${_tagver}-aarch64.tar.gz"
  "https://github.com/cetola/mnt-build/releases/download/pre-${_tagver}-aarch64/headers-${_tagver}-aarch64.tar.gz"
)
source_x86_64=(
  "https://github.com/cetola/mnt-build/releases/download/pre-${_tagver}-x86_64/kernel-${_tagver}-x86_64.tar.gz"
  "https://github.com/cetola/mnt-build/releases/download/pre-${_tagver}-x86_64/headers-${_tagver}-x86_64.tar.gz"
)
source_riscv64=(
  "https://github.com/cetola/mnt-build/releases/download/pre-${_tagver}-riscv64/kernel-${_tagver}-riscv64.tar.gz"
  "https://github.com/cetola/mnt-build/releases/download/pre-${_tagver}-riscv64/headers-${_tagver}-riscv64.tar.gz"
)
sha256sums=(
  'e1fdb3a49865a0b4e4526c035a572181105b20c48102a79e3b3707f9916c5602'
  '2e645ac7eeb7cffee66f3bf01c50b33fb7d22d73e6ae22962d12b97d44a25d10'
  'f61ab5d6b9a6914fe5b458678bc711262f19b711a0104924ec7f4a238396fb1c'
  '0d36ca00044217cbb87e71014017f8a7f04da4de2f8576fca5716f953f19d36f'
  'ed7a95ce5a00ee7aeae02130ea0b2a74bd3b69c85154024b2cd139bc3e91e4c3'
  'b363a1773b49d81b8d333eb842b11e34ed3478bf36157d0a84de161668a71a23'
)
sha256sums_aarch64=(
  '7bc0fde53482ef2e483298607550c4f2ca0b6c64ce369692cf69124aa1dd086e'
  '3e8ed090ed7ffc21095be2f4af49d56944e7c1ebf365ffd66d1ce093c871a256'
)
sha256sums_x86_64=(
  '99d33e21e909a8bf8c7891241001bac27095f6df178404e1b3609de907eab277'
  '58ba638f416ee2260eae19bc3d977e7fde4398acd8a25b30226ee09338da321f'
)
sha256sums_riscv64=(
  'd26adc7ab1379977696810c1aae7d3bc640c6a9fd9ba76f05cc880bda2f4753c'
  '596d8ee3bca93967d838d3fc17eca9be8437b7cf7a07f3c26d6caf212fd46ddd'
)

build() {
  :
}

package_linux-mnt-reform-rc-bin() {
  pkgdesc="Release-candidate Linux kernel for MNT Reform"
  depends=('coreutils' 'dracut' 'kmod' 'cpio')
  optdepends=('linux-mnt-reform-rc-bin-headers: for building modules')
  install='linux-mnt-reform-rc-bin.install'

  cd "$srcdir"

  install -dm755 "$pkgdir/usr/lib/modules/${_kernver}"
  cp -r "lib/modules/${_kernver}"/* "$pkgdir/usr/lib/modules/${_kernver}/"

  case "${CARCH}" in
    aarch64|riscv64)
      if [[ "${CARCH}" == aarch64 ]]; then
        _image='arch/arm64/boot/Image'
      else
        _image='arch/riscv/boot/Image'
      fi
      install -Dm644 "$_image" \
        "$pkgdir/boot/Image-linux-mnt-reform-rc"

      install -dm755 "$pkgdir/boot/dtbs"
      for dtb in *.dtb; do
        [[ -f "$dtb" ]] || continue
        install -Dm644 "$dtb" "$pkgdir/boot/dtbs/$dtb"
      done

      install -Dm644 "$srcdir/extlinux.conf.example" \
        "$pkgdir/usr/share/linux-mnt-reform-rc-bin/extlinux.conf.example"

      install -Dm755 "$srcdir/mnt-reform-rc-extlinux" \
        "$pkgdir/usr/bin/mnt-reform-rc-extlinux"
      ;;
    x86_64)
      install -Dm644 'arch/x86/boot/bzImage' \
        "$pkgdir/boot/vmlinuz-linux-mnt-reform-rc"
      ;;
    *)
      echo "Unsupported architecture: ${CARCH}" >&2
      return 1
      ;;
  esac

  install -Dm644 "$srcdir/mnt-reform-rc-initramfs.hook" \
    "$pkgdir/usr/share/libalpm/hooks/mnt-reform-rc-initramfs.hook"

  install -Dm755 "$srcdir/mnt-reform-rc-initramfs.sh" \
    "$pkgdir/usr/lib/linux-mnt-reform-rc-bin/mnt-reform-rc-initramfs.sh"

  if [[ "${CARCH}" == aarch64 ]]; then
    install -Dm644 "$srcdir/mnt-reform-display.conf" \
      "$pkgdir/usr/lib/dracut/dracut.conf.d/40-mnt-display-rc.conf"
  fi
}

package_linux-mnt-reform-rc-bin-headers() {
  pkgdesc='Header files and scripts for building modules for linux-mnt-reform-rc-bin kernel'
  depends=('perl' "linux-mnt-reform-rc-bin=${pkgver}-${pkgrel}")

  cd "$srcdir/linux-${_tagver}"

  install -dm755 "$pkgdir/usr/lib/modules/${_kernver}/build"
  echo 'Installing pre-prepared kernel headers...'
  cp -a . "$pkgdir/usr/lib/modules/${_kernver}/build"
}
