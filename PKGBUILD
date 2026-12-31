# Maintainer: czyt <czytcn@gmail.com>
pkgname=anser-client-bin
pkgver=0.22.2
pkgrel=1
pkgdesc="Native desktop client for Anser (雁字): the inbox, the sender and the delivery log of a self-hosted notification service"
arch=('x86_64')
url="https://github.com/ca-x/anser"
license=('Apache-2.0' 'MIT')
provides=("anser-client=${pkgver}")
conflicts=('anser-client')
# The program is written for GTK 4 and the web view of WebKitGTK 6.0.
depends=('alsa-lib' 'cairo' 'fontconfig' 'gcc-libs' 'glib2' 'glibc' 'graphene'
         'gst-plugins-base-libs' 'gstreamer' 'gtk4' 'harfbuzz' 'libsoup3'
         'pango' 'systemd-libs' 'webkitgtk-6.0')
options=('!strip' '!debug')

# The release carries the client for Linux and a list of checksums. The file
# name in the release has no version in it, so the local copy gets one: a new
# release must not be served from the cache of the last one.
_tarball="anser-client-${pkgver}-linux-x86_64.tar.gz"

source=("LICENSE-${pkgver}::https://github.com/ca-x/anser/raw/refs/tags/v${pkgver}/LICENSE")
source_x86_64=("${_tarball}::https://github.com/ca-x/anser/releases/download/v${pkgver}/anser-client-linux-x86_64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('fc724be7ce7cbdfadfe460792563f4b2979f908ab5cd468e4f7c5db9ddd7cb6d')

package() {
    # The program looks for its data next to itself, so the whole directory of
    # the release is installed unchanged. The name of that directory is the
    # name of the app, which follows the language of the release.
    local apps=("${srcdir}"/*/App)
    [[ ${#apps[@]} == 1 && -x "${apps[0]}" ]] || return 1
    local appdir="${apps[0]%/App}"
    install -d "${pkgdir}/usr/lib/anser-client"
    cp -a "${appdir}/." "${pkgdir}/usr/lib/anser-client/"

    # The desktop entry of the release starts a program called "App" that sits
    # next to it; the package gives the client a command of its own.
    install -Dm644 "${pkgdir}/usr/lib/anser-client/io.github.cax.anser.desktop" \
        "${pkgdir}/usr/share/applications/io.github.cax.anser.desktop"
    sed -i 's|^Exec=.*|Exec=anser-client %u|' \
        "${pkgdir}/usr/share/applications/io.github.cax.anser.desktop"

    install -Dm644 "${pkgdir}/usr/lib/anser-client/io.github.cax.anser.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/io.github.cax.anser.png"

    install -d "${pkgdir}/usr/bin"
    ln -s /usr/lib/anser-client/App "${pkgdir}/usr/bin/anser-client"

    install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -m644 "${srcdir}"/LICENSE-*.txt "${pkgdir}/usr/share/licenses/${pkgname}/"
}
