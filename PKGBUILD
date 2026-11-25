# Maintainer: Stefan Schüller <sschueller@techdroid.com>
# Contributor: Pippo Peppo <abc@gmx.ch>, Sebastian Weisgerber <sweisgerber.dev@gmail.com>
pkgname=synology-note-station-v3
pkgver=3.0.0_930
pkgrel=1
pkgdesc="Synology Note Station Client 3.x, for Note Station on DSM 7.0 and above"
arch=('x86_64')
url="https://www.synology.com/support/download/"
license=('(C) Synology: Proprietary')
depends=('gtk3' 'nss' 'at-spi2-core' 'alsa-lib' 'libcups' 'libnotify' 'libsecret' 'libxss'
         'libxtst' 'mesa' 'xdg-utils')
optdepends=('libappindicator-gtk3: tray icon support')
# Prebuilt Electron bundle: do not strip, it is already stripped upstream.
options=('!strip')
# The 2.x client is a separate package (synology-note-station) on purpose:
# 3.x requires DSM 7.0+ and does not import unsynced local notes.
# https://www.synology.com/en-us/support/download
# https://global.synologydownload.com/download/Utility/NoteStationClientV2/3.0.0-930/Linux/x86_64/synology-note-station-client-v2-3.0.0-930-linux-amd64.deb
_ver="${pkgver/_/-}"
_pkgfile="synology-note-station-client-v2-${_ver}-linux-amd64.deb"
source=("https://global.synologydownload.com/download/Utility/NoteStationClientV2/${_ver}/Linux/x86_64/${_pkgfile}")
sha256sums=('83fe3a0fc776c6e105371e0138428b4647bd95db068998f2c9274c1f83e3fd8e')

prepare() {
    cd "$srcdir"
    bsdtar -xf "$_pkgfile" data.tar.xz
}

package() {
    tar -xJf "$srcdir"/data.tar.xz -C "$pkgdir"

    # The upstream desktop file calls the binary by its absolute path; these
    # symlinks are only a convenience for starting the client from a terminal.
    install -d "$pkgdir/usr/bin"
    ln -s "/opt/Synology Note Station Client/synology-note-station-client-v2" \
        "$pkgdir/usr/bin/synology-note-station-client-v2"
    ln -s "/opt/Synology Note Station Client/synology-note-station-client-v2" \
        "$pkgdir/usr/bin/synology-note-station-v3"
}
