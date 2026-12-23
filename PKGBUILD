# Maintainer: Audiolinux  audiolinux@fastmail.fm

pkgname=tune-bridge
pkgver=1.0.0.rc21
_pkgver=1.0.0
rc=21
pkgrel=1
pkgdesc="Open Advanced Audio Transport. A bit-perfect, multi-room audio streaming protocol"
arch=('x86_64' 'aarch64')
url="https://mozaiklabs.fr/"
license=('Apache-2.0')
depends=('alsa-lib' )
source=('endpoint.toml' 'LICENSE-SPEC.md' 'tune-bridge.service' 'sysusers.d' 'tmpfiles.d')
source_x86_64=("https://download.tune.audio/$_pkgver-rc"$rc"/tune-endpoint-v$_pkgver-rc"$rc"-linux-x86_64.tar.gz")
source_aarch64=("https://download.tune.audio/$_pkgver-rc"$rc"/tune-endpoint-v$_pkgver-rc"$rc"-linux-aarch64.tar.gz")
sha256sums=('7b93fd1ba99549cba4cf44cf55135f586444c5f9d7c2bb7b2ebbe59139d685b6' '8d41aeac9299be2eaf17339a88df0e636bc22ddfdf69540c603905b37bac5607' 'bfdf3f42d3c512a9f1eb355dba56e3f397c0ad872d6e5e7a9966303c101668b0' '7f66061217526a31b49d0d6daa5e608edef75b5709ebb745b6c86fa85ba03785' '3b2409b23e44f4143138f9a7a6bdd5e92cc68462ef80b1ca11ce5a45122537d9')
sha256sums_x86_64=('488087bf311b09c2d674b538ef0cd9e59b1baf59ea7dd2654f301eebf2b639ed')
sha256sums_aarch64=('4caf7134deebd16e8302df330f4da15309a3786a8ac5da66f3ccc62271014af5')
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
