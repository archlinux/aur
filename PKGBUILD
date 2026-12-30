# Maintainer: Harsh Sharma <harsh@codelif.in>

pkgname=ytuff-bin
pkgver=1.0.5
pkgrel=1
pkgdesc="Terminal music player for local files and YouTube Music"
arch=('x86_64')
url="https://github.com/life2harsh/ytuff"
license=('GPL-3.0-or-later')
depends=(
  'alsa-lib'
  'ffmpeg'
  'glib2'
  'glibc'
  'gtk3'
  'libgcc'
  'libsoup3'
  'openssl-3'
  'webkit2gtk-4.1'
)
provides=('ytuff')
conflicts=('ytuff')
source=("https://github.com/life2harsh/ytuff/releases/download/v${pkgver}/ytuff-linux-${CARCH}-arch.tar.gz")
sha256sums=('96c3e0f2f3a3fe74e0e20996728d98fff2ace9f2e3f8a639ce69b9deac0aeae4')

package() {
  install -Dm755 "ytuff-linux-${CARCH}/ytuff" "$pkgdir/usr/bin/ytuff"
}
