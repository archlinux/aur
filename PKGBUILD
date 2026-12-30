# Maintainer: Audiolinux  audiolinux@fastmail.fm

pkgname=tune-bridge
pkgver=1.0.1
pkgrel=1
pkgdesc="Open Advanced Audio Transport. A bit-perfect, multi-room audio streaming protocol"
arch=('x86_64' 'aarch64')
url="https://mozaiklabs.fr/"
license=('Apache-2.0')
depends=('alsa-lib' )
source=('sysusers.d' 'tmpfiles.d')
source_x86_64=("https://download.tune.audio/$pkgver/tune-endpoint-v$pkgver-linux-x86_64.tar.gz")
source_aarch64=("https://download.tune.audio/$pkgver/tune-endpoint-v$pkgver-linux-aarch64.tar.gz")
sha256sums=('7f66061217526a31b49d0d6daa5e608edef75b5709ebb745b6c86fa85ba03785' '3b2409b23e44f4143138f9a7a6bdd5e92cc68462ef80b1ca11ce5a45122537d9')
sha256sums_x86_64=('7a1fe7745ae0d1088ba7b83334fb3e890f45c537bed2e97c23e58c1359688018')
sha256sums_aarch64=('1ffe3d6646bf87aa4235a4af0225fd0ea755b20fea901a7d32e0515085ed2fd9')
install=$pkgname.install
backup=(etc/tune-bridge/config.toml)

package() {
install -Dm755 tune-bridge $pkgdir/usr/bin/tune-bridge
install -Dm644 config.toml.exemple $pkgdir/etc/tune-bridge/config.toml
install -Dm644 LISEZMOI.txt $pkgdir/usr/share/doc/tune-bridge/LISEZMOI.txt
install -Dm644 tune-bridge.service $pkgdir/usr/lib/systemd/system/tune-bridge.service 
install -Dm644 tmpfiles.d $pkgdir/usr/lib/tmpfiles.d/tune-bridge.conf
install -Dm644 sysusers.d $pkgdir/usr/lib/sysusers.d/tune-bridge.conf
install -Dm644 LICENSE-OAAT.txt $pkgdir/usr/share/licenses/tune-bridge/LICENSE-OAAT.txt
}
