# Maintainer: Nícolas F. R. A. Prado <n at nfraprado dot net>
pkgname=gnome-shell-extension-nowplaying-card
_uuid=nowplaying@epogonii.github.io
_reponame=nowplaying-card
pkgver=1.0.24
pkgrel=1
pkgdesc="GNOME shell extension to display an animated equalizer in the top panel and a media card for any MPRIS player."
arch=('any')
url="https://github.com/epogonii/nowplaying-card"
license=('GPL-2.0-or-later')
depends=('gnome-shell')
optdepends=('gst-plugins-good: audio spectrum analyzer support')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2269ba4d99b07a1a2934f8dc980aea372c0c98820b0c58161b7a4897915c65cc')

build() {
  cd "$_reponame-$pkgver"
  gnome-extensions pack \
    --extra-source=spectrum.js \
    --extra-source=icons
}

package() {
  cd "$_reponame-$pkgver"
  install -dm755 "$pkgdir/usr/share/gnome-shell/extensions/$_uuid"
  bsdtar -xf "$_uuid.shell-extension.zip" -C "$pkgdir/usr/share/gnome-shell/extensions/$_uuid/" --no-same-owner
  install -dm755 "$pkgdir/usr/share/glib-2.0"
  mv "$pkgdir"/usr/share/gnome-shell/extensions/*/schemas "$pkgdir/usr/share/glib-2.0"
  mv "$pkgdir"/usr/share/gnome-shell/extensions/*/locale "$pkgdir/usr/share"
}
