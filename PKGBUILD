# Maintainer: Stephano Cetola <stephano@cetola.net>

pkgbase=linux-mnt-reform-bin
pkgname=('linux-mnt-reform-bin' 'linux-mnt-reform-bin-headers')
pkgver=7.3.7.reform1
pkgrel=1
_base_kernel_version="${pkgver%%.reform*}"
# The kernel always reports three numbers: 7.4 is 7.4.0.
_kernbase="${_base_kernel_version}"
[[ "$_kernbase" == *.*.* ]] || _kernbase+=".0"
_kernver="${_kernbase}-reform${pkgver##*.reform}"
arch=('aarch64' 'x86_64')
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
sha256sums=(
  '19f4c4f1606daa548e5b8b9f007f76f11b57a205f6fb8217540858eafe132ee7'
  'ba1fd240b95d315889012729d29614530fd1d5ae75495b6a6cb0693b656f5d6d'
  '24e36fc74f7aa27fe699e5eac923c14ae80c7bc85038cfab3d8cd93148d7cb3e'
  '4e43725579da491b32c5b7908c034eb2f62335b4187f9af084db342a6b1a8481'
)
sha256sums_aarch64=(
  '9a2c84dab7c3b624d8aa5fb210e5bf296d12f7137200f727db279373ae11d40e'
  '8fc6b999e8d6de5b8c153cf4025588f45b3276858cec765db563454e0642c080'
)
sha256sums_x86_64=(
  '9b52073c7089eca1b280485f785e10d632a3d3830253ceb63d0077457d26be37'
  '80fadf5247f6192cca57a035c025397ff1f3ec1f2ee0edabb358483ef7a20fea'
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
    aarch64)
      install -Dm644 'arch/arm64/boot/Image' \
        "$pkgdir/boot/Image-linux-mnt-reform"

      install -dm755 "$pkgdir/boot/dtbs"
      for dtb in *.dtb; do
        [[ -f "$dtb" ]] || continue
        install -Dm644 "$dtb" "$pkgdir/boot/dtbs/$dtb"
      done

      install -Dm644 "$srcdir/extlinux.conf.example" \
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
