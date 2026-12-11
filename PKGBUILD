# Maintainer: Stephano Cetola <stephano@cetola.net>
#

pkgbase=linux-mnt-reform-rc-bin
pkgname=('linux-mnt-reform-rc-bin' 'linux-mnt-reform-rc-bin-headers')
pkgver=7.4.rc5.reform1
pkgrel=1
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
  'a3425774fa2330dcf254e566dc4be3ed1b4f163e72663d14eca47081f2ee76e7'
  '2b6d059b07ea0bcffe227b22aeadf561c98d06efdea8a0af13787e167c9e5192'
  'f61ab5d6b9a6914fe5b458678bc711262f19b711a0104924ec7f4a238396fb1c'
  '831ed029cf7ea8be54e83775ae1e14e04ed841a2535a35b22b0600abc1cfb828'
  'f7034121c57e8e99bc5d542baae8c1f4a90c8b70bace6ba655ef691bbb15f205'
)
sha256sums_aarch64=(
  '02da847ddc75cbb9242c1a97999e8b3aa7d40bd7d68a64fc31d2fbe3b8f07376'
  'cfdb78f118fa8bba981be73ea692f9149f20a74c8bb00b476fa63dba7f4cd4fd'
)
sha256sums_x86_64=(
  '5f6c38ea0c3041d2960ea27506fced97aeb54fa52951b0db6275da913ab5e2be'
  '1890cc02ec09721c15a3f9ef1a4aedb9132b8655edbd33fb850ea60ecc044cf4'
)
sha256sums_riscv64=(
  '41151315c7b274000033ae2f11efffddc68410537930c103019e6d66666b31f2'
  '675f623c4c9866249b3a632dcd46b8de2463998aafcb954b72f435e505f4dee5'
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
}

package_linux-mnt-reform-rc-bin-headers() {
  pkgdesc='Header files and scripts for building modules for linux-mnt-reform-rc-bin kernel'
  depends=('perl' "linux-mnt-reform-rc-bin=${pkgver}-${pkgrel}")

  cd "$srcdir/linux-${_tagver}"

  install -dm755 "$pkgdir/usr/lib/modules/${_kernver}/build"
  echo 'Installing pre-prepared kernel headers...'
  cp -a . "$pkgdir/usr/lib/modules/${_kernver}/build"
}
