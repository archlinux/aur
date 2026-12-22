# Maintainer: Ashley Piller <ashley@purrr.chat>
# Prebuilt native desktop client for purrr, taken from the .deb of the release.
pkgname=purrr-client-bin
_pkgname=purrr
pkgver=0.1.15
pkgrel=1
pkgdesc="Native desktop client for purrr, the cozy, independent chat that comes next (prebuilt binary)"
arch=('x86_64')
url="https://purrr.chat"
license=('AGPL-3.0-or-later')
# WebKitGTK loads its audio/video plugins at runtime; without them the app
# crashes as soon as a chat shows a video.
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'gst-plugins-base' 'gst-plugins-good' 'gst-libav')
provides=('purrr-client')
conflicts=('purrr-client' 'purrr-client-git')
options=('!strip' '!debug')
# The .deb Tauri produces already carries the binary, .desktop entry and icons.
source=("${_pkgname}-${pkgver}.deb::https://git.purrr.chat/purrr.chat/purrr-client/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
noextract=("${_pkgname}-${pkgver}.deb")
sha256sums=('f99674b1a21c62a1d1de9c592fe97834cc17b070ddf8c2cc9a73d3cf82854c78')

package() {
    # A .deb is an `ar` archive; bsdtar (libarchive) reads it directly.
    bsdtar -xf "${srcdir}/${_pkgname}-${pkgver}.deb" -C "${srcdir}"
    # The payload (binary, .desktop entry, icons) lives in data.tar.*.
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"
}
