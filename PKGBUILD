# Maintainer: Utku Helvacı <utku.helvaci.tux@gmail.com>
pkgname=midis2jam2-bin
_pkgname=midis2jam2
pkgver=2.2.0
pkgrel=1
pkgdesc="🎶 A remaster of MIDIJam, a 3D MIDI file visualizer."
# Upstream has only published a Linux x86_64 jar since 2.0.0
arch=('x86_64')
url="https://github.com/wyskoj/midis2jam2"
license=('GPL-3.0-only')
depends=('java-runtime>=21' 'hicolor-icon-theme' 'sh')
provides=("$_pkgname")
conflicts=("$_pkgname")
_jar="$_pkgname-linux-x64-$pkgver-release.jar"
# The icon is pinned to a commit so the URL survives upstream moving or deleting .idea/
source=("$url/releases/download/v$pkgver/$_jar"
        "$_pkgname.svg::https://raw.githubusercontent.com/wyskoj/$_pkgname/cd68e0e950e63065821c495be58be370edf70367/.idea/icon.svg"
        "$_pkgname.sh"
        "$_pkgname.desktop")
noextract=("$_jar")
sha512sums=('db2012467abf6efb38837defe4207212293006eb01925748afdae244f5171ba484dc34d077ebd435f00d6b5230a340330196fd67397daf6b02b51d0c03db6863'
            'b2d82ffe943cae60cffa9f89a200f6f33b02e036f564751ce93e51e239e51dbe11279d7b7ac2677875baf76729968328f429b3a67a745e356b2665e46a3818de'
            '6121c65a25462ad2ff199ea5c03ff92716f07bfefbb2255c0472f7d7268f997079edc6eb31c70cfa24a0543133f96c9a6406af745db41ec7b67f57e2d92b2abb'
            '13c42b80c5d45ff5ac23ca34691e501accaa498cdee8d3d088784044dad6f27fe9e2eb02b1a0735171783ebd11af1c621d6dc3d39e142811a0a570e8661d0a47')

package() {
  install -Dm644 "$_jar" "$pkgdir/usr/share/java/$_pkgname/$_pkgname.jar"
  install -Dm755 "$_pkgname.sh" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$_pkgname.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "$_pkgname.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgname.svg"
}
