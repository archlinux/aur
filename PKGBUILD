# Maintainer: agony <27015 at riseup dot net>

pkgname=greenmask-bin
pkgver=0.3.2
pkgrel=1
pkgdesc='PostgreSQL dump, anonymization and restore tool (prebuilt)'
arch=('x86_64' 'aarch64' 'armv7h' 'armv6h' 'riscv64' 'powerpc64le')
url='https://github.com/GreenmaskIO/greenmask'
license=('Apache-2.0')
depends=('postgresql-libs')
provides=("greenmask=${pkgver}")
conflicts=('greenmask')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("greenmask-${pkgver}-amd64.tar.gz::${_release}/greenmask-linux-amd64.tar.gz")
source_aarch64=("greenmask-${pkgver}-arm64.tar.gz::${_release}/greenmask-linux-arm64.tar.gz")
source_armv7h=("greenmask-${pkgver}-armv7.tar.gz::${_release}/greenmask-linux-armv7.tar.gz")
source_armv6h=("greenmask-${pkgver}-armv6.tar.gz::${_release}/greenmask-linux-armv6.tar.gz")
source_riscv64=("greenmask-${pkgver}-riscv64.tar.gz::${_release}/greenmask-linux-riscv64.tar.gz")
source_powerpc64le=("greenmask-${pkgver}-ppc64le.tar.gz::${_release}/greenmask-linux-ppc64le.tar.gz")
sha256sums_x86_64=('99cb64d6f42f897eee54b7c4a8251bd32e2d1201615152f8acf38e3b52640ed7')
sha256sums_aarch64=('e8a9ea709d27ef762dcdfff3d25bb1559979148fd2649e7a2c9caffe7b6a79d2')
sha256sums_armv7h=('895dff855f4150fb5357317cc7cbdd6010d834674cae022eed4eed7786b5e250')
sha256sums_armv6h=('e69cdf6201c65838f1491eda4f5eb38547fd4db69b882a40701707059308e2e6')
sha256sums_riscv64=('4bda7f3ea7dc5ecd3139c10a8792ea2d3e553697937ac22a9de9a6e26cf9d07a')
sha256sums_powerpc64le=('2b508193ca611ae1d62075dc32402b99df9b9a56220f47657958edba124c7f7c')

build() {
  for shell in bash fish zsh; do
    ./greenmask completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 greenmask -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/greenmask"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/greenmask.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_greenmask"
}
