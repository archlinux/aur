pkgname=uu-linux-hybrid-bin
pkgver=20261219.1
pkgrel=1
pkgdesc='Unofficial Linux client for NetEase UU using Rust and Wine'
arch=(x86_64)
url='https://github.com/Scarecrow928/uu-linux-hybrid'
license=(MIT)
options=(!debug !lto)
depends=(bash sudo shadow glibc libgcc systemd wine libpcap 7zip bind ca-certificates curl iproute2 nftables openssl slirp4netns util-linux)
source=("uu-linux-hybrid-20261219.1-arch-x86_64.tar.gz::$url/releases/download/v20261219.1/uu-linux-hybrid-20261219.1-arch-x86_64.tar.gz")
sha256sums=('d75b12aa8c438fad12611880ea7dae0acc39462f763a70a3d5c9c7e716ba5f52')
provides=("uu-linux-hybrid=$pkgver")
conflicts=(uu-linux-hybrid)

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
