# Maintainer: agony <27015 at riseup dot net>

pkgname=voyager-bin
pkgver=2.49.1
pkgrel=1
pkgdesc='Mobile-first client for Lemmy and PieFed (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/aeharding/voyager'
license=('AGPL-3.0-only')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
optdepends=('gst-plugins-good: audio and video playback')
provides=("voyager=${pkgver}")
conflicts=('voyager')
_release="${url}/releases/download/${pkgver}"
source_x86_64=("${_release}/Voyager-Linux-x86_64-${pkgver}.deb")
source_aarch64=("${_release}/Voyager-Linux-aarch64-${pkgver}.deb")
sha256sums_x86_64=('b00ccf797b4384bc3c86f3ec20924cb54683de7a188d5cf0368ca19e68fab884')
sha256sums_aarch64=('b157c88a6b21ebdbbb6963f64a89ff56dd56971be015e0be571acb687320c72a')

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
}
