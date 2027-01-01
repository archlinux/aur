# Maintainer: Shadowbee <shadowbee dot contact at proton dot me>
pkgname=flow-tube-bin
_pkgname=flow-tube
_pkgver=0.1.0-beta4
pkgver=${_pkgver//-/_}
pkgrel=1
pkgdesc="Flow-Tube Desktop App"
arch=('x86_64' 'aarch64')
url="https://github.com/Flow-Tube/Flow-Desktop"
license=('GPL-3.0-only')
depends=(
    'libgcc'
    'gdk-pixbuf2'
    'nodejs'
    'gtk3'
    'hicolor-icon-theme'
    'glibc'
    'libsoup3'
    'cairo'
    'dbus'
    'webkit2gtk-4.1'
    'libgcc'
    'glib2'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
source_x86_64=("$pkgname-$pkgver-x86-64::$url/releases/download/v${_pkgver}/Flow_${_pkgver}_linux_x86_64.rpm")
source_aarch64=("$pkgname-$pkgver-aarch64::$url/releases/download/v${_pkgver}/Flow_${_pkgver}_linux_aarch64.rpm")
sha256sums_x86_64=('cc5336fac2512df358de9a7513e13f5289c0643ad0964d48a48c061ff01217de')
sha256sums_aarch64=('468626ca67064da731722920145bc745a4dcdf7bf5e1d817082426d2045d6b55')
options=('!strip')

package() {
    install -Dsm755 usr/bin/flow-desktop-beta "$pkgdir/usr/bin/flow-desktop-beta"

    install -Dm644 usr/lib/Flow\ Beta/sidecar/integrity.cjs "$pkgdir/usr/lib/Flow\ Beta/sidecar/integrity.cjs"
    install -Dm644 usr/lib/Flow\ Beta/sidecar/nsig.cjs "$pkgdir/usr/lib/Flow\ Beta/sidecar/nsig.cjs"

    install -Dm755 "usr/share/applications/Flow Beta.desktop" "$pkgdir/usr/share/applications/Flow Beta.desktop"

    for _size in 32x32 128x128 256x256 256x256@2 512x512; do
        install -Dm644 "usr/share/icons/hicolor/$_size/apps/flow-desktop-beta.png" "$pkgdir/usr/share/icons/hicolor/$_size/apps/flow-desktop-beta.png"
    done

}
