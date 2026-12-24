# Maintainer: fabiogsilva95

pkgname=iolegenda-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Baixa e sincroniza legendas em português do Brasil (downloads and syncs Brazilian Portuguese subtitles)'
arch=('x86_64')
url='https://github.com/fabiogomes95/iolegenda'
license=('GPL-3.0-only')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gstreamer' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'subliminal' 'webkit2gtk-4.1')
optdepends=('python-ffsubsync: sincronizar pelo áudio, quando o vídeo não traz legenda embutida')
provides=('iolegenda')
conflicts=('iolegenda')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/iolegenda_${pkgver}_amd64.deb")
noextract=("iolegenda_${pkgver}_amd64.deb")
sha256sums=('55d2f185c58351e5ee8f43335ba1da8ade36c05a539435f3c6c67d6a90f02fc8')

package() {
  bsdtar -xOf "iolegenda_${pkgver}_amd64.deb" 'data.tar.*' | bsdtar -xf - -C "$pkgdir" --no-same-owner
}
