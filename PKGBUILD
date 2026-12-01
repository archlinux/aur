# Contributor: Lēctia (Eden) Landau <lectia@wizard.enterprises>
# Maintainer: tee < teeaur at duck dot com >
pkgname=anywherelan-bin
pkgver=0.21.0
pkgrel=1
pkgdesc="Peer-to-peer mesh VPN and socks5 proxy (CLI/server version, prebuilt)"
arch=('x86_64' 'aarch64' 'armv7h' 'i686')
url="https://github.com/anywherelan/awl"
license=('MPL-2.0')
provides=('anywherelan')
conflicts=('anywherelan')
source_x86_64=("$url/releases/download/v$pkgver/awl-linux-amd64-v$pkgver.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/awl-linux-arm64-v$pkgver.tar.gz")
source_armv7h=("$url/releases/download/v$pkgver/awl-linux-arm-v$pkgver.tar.gz")
source_i686=("$url/releases/download/v$pkgver/awl-linux-386-v$pkgver.tar.gz")
b2sums_x86_64=('897cd915d87df46a2f6592c41f26cb4e4163d1b4e3204f51f6c8ffa33f54b38ab5777e0f0394e327225c3e9d8c8e42356417833260591b31bd84e822bffa7458')
b2sums_aarch64=('d09445480d79445b83cab62bb051498ebe26efbffe59cad43ad83426f9de4e1ba4bd3413c67cdfe20cbc81f0f73ba560ef36f70913502d9c8855f0905d041c14')
b2sums_armv7h=('fd827d1f757daeaa55ddb557c2909d8c84c41ff879120c4f0c5df444456973bf79135299dd5b7e96e245bb683f9adb0450402d26916e0eeebacc15614a35cb8b')
b2sums_i686=('9cb149a92782327847f117b16df348c4c2f826580dcc3e7825bf9a1cf9fd5f0b018ada53de130a810bdd55dd58ca25e58ddad179dd3e91c46c6fd7cb1b1f04fc')

package() {
  install -Dm755 awl "$pkgdir/usr/bin/awl"
}
