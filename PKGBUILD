# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=whatpulse-pcap-service
pkgver=1.5.2
pkgrel=1
pkgdesc="External PCap service for WhatPulse network monitoring"
arch=('x86_64')
url="https://github.com/whatpulse/linux-external-pcap-service"
license=('LicenseRef-WhatPulse-CC-BY-NC-4.0')
depends=('glibc' 'libgcc' 'libstdc++' 'libpcap')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('e47ad6abf054c4d1a803be1230e56f164a300e9f4015f08803bea9725ce9f950')

build() {
  make shared \
    CC="${CXX:-g++}" \
    CFLAGS="$CPPFLAGS $CXXFLAGS -std=c++17 -pthread" \
    LDFLAGS="$LDFLAGS -lpcap -pthread"
}

package() {
  install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$pkgname.service" "$pkgdir/usr/lib/systemd/system/$pkgname.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
