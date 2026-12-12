# Maintainer: crl <crl18039102576@126.com>

pkgname=nvcomp
pkgver=6.1.0.15
pkgrel=1
pkgdesc="NVIDIA nvCOMP is a high-speed data compression and decompression library optimized for NVIDIA GPUs."
url="https://developer.nvidia.com/nvcomp"
arch=('x86_64')
license=('custom')
depends=('libgcc' 'libstdc++' 'cuda')
source=("https://developer.download.nvidia.com/compute/nvcomp/redist/nvcomp/linux-x86_64/nvcomp-linux-x86_64-${pkgver}_cuda13-archive.tar.xz")
sha256sums=('6ae05e27ccab303fdb29009605a6ddf5abfc64be7fd95ae43c5e615bf69d3376')


package() {
    cd "$srcdir/nvcomp-linux-x86_64-${pkgver}_cuda13-archive"
    
    mkdir -p "$pkgdir/usr"
    cp -r include "$pkgdir/usr"
    cp -r lib "$pkgdir/usr"
    cp -r bin "$pkgdir/usr"

    install -Dm644 "LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
