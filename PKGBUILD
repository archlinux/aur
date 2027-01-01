# Maintainer: Romain Bazile <gromain.baz@gmail.com>
pkgname=shutter-encoder
pkgver=20.6
pkgrel=1
pkgdesc="Converter for all formats video|audio|image professionnals codecs and standards - swiss knife tool for Linux"
arch=("x86_64")
url="https://www.shutterencoder.com/"
license=('GPL')
depends=(glibc gcc-libs zlib bzip2 perl alsa-lib fontconfig freetype2 libx11 libxext libxi libxrender libxtst
         libsndfile libxml2-legacy util-linux-libs vulkan-icd-loader)
source=("https://www.shutterencoder.com/Shutter%20Encoder%20$pkgver%20Linux%2064bits.deb")
options=('!strip')

sha256sums=('41e09f81255669179995abd51da763f26823fb41f371ad0d7e4c8585650bcda0')

package() {
    # The deb is a jpackage image living entirely in /opt/shutter-encoder
    # (bundled JRE and tools, resolved relative to the jar).
    tar -xf "${srcdir}"/data.tar.zst -C "${pkgdir}"/

    # Menu entries: the deb registers these from postinst with xdg-desktop-menu
    install -Dm644 -t "${pkgdir}"/usr/share/applications/ \
        "${pkgdir}"/opt/shutter-encoder/lib/shutter-encoder-Shutter_Encoder.desktop \
        "${pkgdir}"/opt/shutter-encoder/lib/shutter-encoder-Shutter_Encoder_High-DPI.desktop

    install -Dm644 "${pkgdir}"/opt/shutter-encoder/lib/Shutter_Encoder.png \
        "${pkgdir}"/usr/share/pixmaps/shutter-encoder.png

    # Command on PATH
    install -d "${pkgdir}"/usr/bin
    ln -s "/opt/shutter-encoder/bin/Shutter Encoder" "${pkgdir}"/usr/bin/shutter-encoder
}
