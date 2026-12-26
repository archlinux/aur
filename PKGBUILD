# Maintainer: Marlon Kranz <dev@marlonkranz.com>
pkgname=cast-helper-bin
_pkgname=cast-helper
pkgver=0.4.0
pkgrel=1
pkgdesc="Chromecast and AirPlay mirroring and media playback, shared by the Dux Shell Cast plugin and other apps (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/Conava/cast-helper"
license=('MIT')
depends=('glibc' 'avahi' 'gstreamer' 'gst-plugins-base' 'gst-plugins-bad' 'gst-plugin-pipewire' 'gst-plugin-va')
optdepends=('nvidia-utils: encoding on NVIDIA GPUs'
            'gst-plugins-ugly: encoding on the CPU'
            'gst-plugins-good: more formats, photos, and niri on Intel GPUs'
            'gst-libav: converting videos'
            'libheif: HEIC photos'
            'doubletake-bin: AirPlay mirroring')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/Conava/cast-helper/v$pkgver/LICENSE")
source_x86_64=("$_pkgname-$pkgver-x86_64::$url/releases/download/v$pkgver/$_pkgname-x86_64")
source_aarch64=("$_pkgname-$pkgver-aarch64::$url/releases/download/v$pkgver/$_pkgname-aarch64")
sha256sums=('fb33b89e664985fce73ca1a81265b63c3d741593ef8a4dd94f70d00490a5fdd1')
sha256sums_x86_64=('42d1eb83c86450e165b91b0c94c1cb3e7b12a0693b09a3d2fc1318d217c7aa5a')
sha256sums_aarch64=('c6e4ebc3c261e5b708c305d6dac466207f030779f3fc10bd1123ec97fe34d458')

package() {
  install -Dm755 "$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
