pkgname=uu-linux-hybrid-bin
pkgver=20261222.1
pkgrel=1
pkgdesc='Unofficial Linux client for NetEase UU using Rust and Wine'
arch=(x86_64)
url='https://github.com/Scarecrow928/uu-linux-hybrid'
license=(MIT)
options=(!debug !lto)
depends=(bash sudo shadow glibc libgcc systemd wine libpcap 7zip bind ca-certificates curl iproute2 nftables openssl slirp4netns util-linux)
source=("uu-linux-hybrid-20261222.1-arch-x86_64.tar.gz::$url/releases/download/v20261222.1/uu-linux-hybrid-20261222.1-arch-x86_64.tar.gz")
sha256sums=('e6129e07c4a186848b728ccb49c187f7c3e3362517b4fa5182b02c860bcfd09b')
provides=("uu-linux-hybrid=$pkgver")
conflicts=(uu-linux-hybrid)

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
