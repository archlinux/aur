pkgname=uu-linux-hybrid-bin
pkgver=20261229.1
pkgrel=1
pkgdesc='Unofficial Linux client for NetEase UU Game Booster using Rust and Wine'
arch=(x86_64)
url='https://github.com/Scarecrow928/uu-linux-hybrid'
license=(MIT)
options=(!debug !lto)
depends=(bash sudo shadow glibc libgcc systemd wine libpcap 7zip bind ca-certificates curl iproute2 nftables openssl slirp4netns util-linux)
source=("uu-linux-hybrid-20261229.1-arch-x86_64.tar.gz::$url/releases/download/v20261229.1/uu-linux-hybrid-20261229.1-arch-x86_64.tar.gz")
sha256sums=('bfec6ab9f6b039f14dafc2258de6e115aa5e566897862d69ea242967992d969f')
provides=("uu-linux-hybrid=$pkgver")
conflicts=(uu-linux-hybrid)

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
