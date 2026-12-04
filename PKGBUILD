# Maintainer: Artem Stasyuk <stasyukartem2@gmail.com>
pkgname=onetagger-bin
pkgver=2.6.5
pkgrel=1
pkgdesc="The ultimate cross-platform tagger for DJs"
arch=('x86_64')
url="https://github.com/fantuz/onetagger"
license=('GPL-3.0-only')
depends=(
    'webkit2gtk-4.1'
    'gtk3'
    'glib2'
    'glibc'
    'alsa-lib'
    'libgcc'
    'cairo'
    'gdk-pixbuf2'
    'libsoup3'
)
optdepends=(
    'gst-plugins-good: For good GStreamer plugins'
    'gst-plugins-bad: For additional GStreamer plugins'
)
conflicts=('onetagger')
source=("https://github.com/fantuz/onetagger/releases/download/v2.6.5/OneTagger-linux-x64.tar.gz"
        "onetagger.png"
        "onetagger.desktop")
sha256sums=('3568634fd947eee3c3b83a4565b050996d5cf462ee009207bcb602598ccccf53'
            '6a0ecc9b2f8d4f2ebb7f168c3158feadaa0a391837034df8856a0c0bde3219aa'
            '308891e4556f602afedfbc5bd9c0ef35b49ff56329cb53ffeb870017b52cbf3d')

package() {
    install -Dm755 "$srcdir/onetagger" "$pkgdir/usr/bin/onetagger"
    install -Dm 644 "${srcdir}/onetagger.png" -t "${pkgdir}/usr/share/pixmaps/"
    install -Dm 644 "${srcdir}/onetagger.desktop" -t "${pkgdir}/usr/share/applications/"
}
