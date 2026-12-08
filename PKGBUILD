# Maintainer: Pierre Chapuis <arch@catwell.info>

pkgname="zml-smi-bin"
pkgver=0.4.0
pkgrel=1
pkgdesc="Universal diagnostic and monitoring tool for GPUs, TPUs and NPUs"
arch=(x86_64 aarch64 armv7h)
url="https://github.com/zml/zml"
license=(Apache-2.0)
depends=(glibc libstdc++ libgcc)
provides=(zml-smi)
conflicts=(zml-smi)

source_x86_64=("https://mirror.zml.ai/zml-smi/v$pkgver/zml-smi-v$pkgver-linux-amd64.tar.zst")
sha256sums_x86_64=("d918c88f4fa8172fa50c2c265b7c1ba4b54780352d85ac45b311dcd3df648e5c")

source_aarch64=("https://mirror.zml.ai/zml-smi/v$pkgver/zml-smi-v$pkgver-linux-arm64.tar.zst")
sha256sums_aarch64=("9616d06b0713aa4eb708e225d811038e4b7d1bb35fe432a9a9531d29b9d86273")

package () {
    mkdir -p "$pkgdir/usr/share"
    mkdir -p "$pkgdir/usr/bin"
    cp -r zml-smi "$pkgdir/usr/share"
    ln -s /usr/share/zml-smi/zml-smi "$pkgdir/usr/bin/zml-smi"
}
