# Maintainer: wasdxl <xiaotianjuewo@foxmail.com>
pkgname=tauritavern-bin
pkgver=2.5.1
pkgrel=1
pkgdesc="SillyTavern desktop client with a Rust backend and a compact native GTK title bar"
arch=('x86_64')
url="https://github.com/LX2000WASD/TauriTavern-aur"
license=('AGPL-3.0-only')
options=('!debug' '!strip')
depends=(
    'webkit2gtk-4.1'
    'gtk3'
    'libsoup3'
    'dbus'
    'libsecret'
    'gstreamer'
    'gst-plugins-base'
    'gst-plugins-good'
)
provides=('tauritavern')
conflicts=('tauritavern')

source=("$url/releases/download/v${pkgver}-${pkgrel}/TauriTavern_${pkgver}_amd64.deb")
sha256sums=('39c3870181783b5825848fccc73a5a1d0791f19592fba2ac4ad66ca97ddf4088')

package() {
    bsdtar -xf "$srcdir/data.tar.gz" --no-same-owner -C "$pkgdir" usr
}
