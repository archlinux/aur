# Maintainer: Audiolinux  audiolinux@fastmail.fm

pkgname=tune-player
pkgver=1.0.1
pkgrel=1
pkgdesc="The Tune desktop app for browsing and listening on this computer"
arch=('x86_64' 'aarch64')
url="https://mozaiklabs.fr/"
license=('custom')
depends=('gtk3' 'webkitgtk-6.0' 'alsa-lib' 'gst-plugins-base' 'gst-plugins-good' 'libayatana-appindicator')
optdepends=('gst-plugins-bad' 'gst-libav' 'gst-plugin-pipewire')
source=('https://download.tune.audio/1.0.1/tune-player-v1.0.1-linux-x86_64.deb')
sha256sums=('ade8b99caf658ed891546981031e364925243b7cb297d89424d1111bdfaaaf0b')

package() {
bsdtar xf data.tar.gz -C "$pkgdir"
}
