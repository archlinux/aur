# Maintainer: coxackie <22049642+coxackie@users.noreply.github.com>
pkgname=geezer
pkgver=0.1.0
pkgrel=1
pkgdesc='Native Deezer music player for GNOME'
arch=(x86_64)
url='https://github.com/coxackie/geezer'
license=('GPL-3.0-only')
depends=(glibc libgcc glib2 cairo graphene hicolor-icon-theme 'gtk4>=1:4.18' 'libadwaita>=1:1.7'
         'gstreamer>=1.24' gst-plugins-base-libs gst-plugins-good
         curl openssl libjpeg-turbo libpng 'cjson>=1.7.19' libxml2
         libgtk-4.so libadwaita-1.so libcurl.so libcrypto.so)

optdepends=('gst-plugin-pipewire: native PipeWire audio output'
            'gst-plugins-base: ALSA audio output')
source=("$url/releases/download/$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('3a7e02f57186069fce1066ee93e20a353cc3ec09b5bd37ee7180c5c93d9d54b1')

build() {
    make -C "$pkgname-$pkgver" PREFIX=/usr
}

check() {
    make -C "$pkgname-$pkgver" PREFIX=/usr check-dev
}

package() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr DESTDIR="$pkgdir" install
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
