# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=bibavpn-desktop-bin
pkgver=1.7.6
pkgrel=2
pkgdesc="BibaVPN desktop GUI (Tauri): DPI-resistant SOCKS5/HTTP tunnel over TLS+WebSocket"
arch=('x86_64')
url="https://github.com/Eljaja/BibaVPN"
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1' 'libsoup3' 'gdk-pixbuf2' 'cairo' 'glib2' 'gstreamer' 'libayatana-appindicator'
         'libgcc' 'libstdc++')
provides=('bibavpn-desktop')
conflicts=('bibavpn-desktop')
# The binary ships with its symbol tables upstream; makepkg's strip removes 3.2 MiB of
# them without touching the program data, and no debug split package is wanted here.
options=('!debug')

_repo=Eljaja/BibaVPN

# The published artifact is named after the GUI app's own version, which upstream
# increments independently of the repository tag: the v1.7.2 release ships
# BibaVPN_0.2.0. Update _appver together with pkgver whenever a release renames the
# asset, and keep pkgver on the tag line so this stays in step with bibavpn-desktop.
_appver=0.2.0

source_x86_64=("${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/BibaVPN_${_appver}_amd64.deb"
               "bibavpn-LICENSE::${url}/raw/v${pkgver}/LICENSE")
sha256sums_x86_64=('dd4910ae17af67cab89f968a7f0df44215650c0325d0fd0e2ec87ecb3743d29a' '2c9a8300f872e1a0170f8cd2bc9aa82448bec4d32d3f1c937834d538e901fef7')

latestver() {
    git ls-remote --tags --refs "$url" |
        sed -nE 's@.*refs/tags/v([0-9]+(\.[0-9]+)*)$@\1@p' | sort -V | tail -1
}

# The .deb carries a plain FHS payload (usr/bin, hicolor icons, a desktop entry and a
# Tauri gstreamer plugin under usr/lib), so its data member installs as-is; makepkg
# has already unpacked the ar archive into the source root. The tray library is
# dlopen'd (libappindicator-sys), which is why it is a dependency despite never
# appearing in the binary's NEEDED entries, and why the .deb ships no licence file of
# its own.
package() {
    bsdtar -xf data.tar.gz -C "${pkgdir}"
    install -Dm644 "${srcdir}/bibavpn-LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
