# Maintainer: Nasir A. <112448715+NasirA1991@users.noreply.github.com>
# Rendered by .github/workflows/release.yml for each v* tag.
pkgname=platinumspoon-beta-bin
pkgver=1.9.0rc1
pkgrel=1
pkgdesc="Bulk downloader for supported file hosts and direct links (beta binary)"
arch=('x86_64')
url="https://github.com/NasirA1991/PlatinumSpoon"
license=('GPL-3.0-only')
depends=('hicolor-icon-theme' 'libxkbcommon-x11' 'xcb-util-cursor' 'xcb-util-image'
         'xcb-util-keysyms' 'xcb-util-renderutil' 'xcb-util-wm' 'nss' 'libcups'
         'alsa-lib' 'libdrm' 'mesa')
optdepends=('chromium: alternative to the bundled CAPTCHA browser'
            '7zip: alternative to the bundled 7-Zip')
provides=('platinumspoon')
conflicts=('platinumspoon' 'platinumspoon-git' 'platinumspoon-bin')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v1.9.0-rc1/PlatinumSpoon-1.9.0-linux-x86_64.tar.gz")
sha256sums=('de62b0ecc50554fecc48a2ebeac1aa5593e6e223238ff3d732a53289bca83b9c')

package() {
    local _bundle="$srcdir/PlatinumSpoon-1.9.0-linux-x86_64"
    install -d "$pkgdir/opt/platinumspoon"
    cp -a "$_bundle/PlatinumSpoon/." "$pkgdir/opt/platinumspoon/"

    install -dm0755 "$pkgdir/usr/bin"
    printf '#!/bin/sh\nexec /opt/platinumspoon/PlatinumSpoon "$@"\n' > "$pkgdir/usr/bin/platinumspoon"
    chmod 0755 "$pkgdir/usr/bin/platinumspoon"

    install -Dm644 "$_bundle/io.github.NasirA1991.PlatinumSpoon.desktop" \
        "$pkgdir/usr/share/applications/io.github.NasirA1991.PlatinumSpoon.desktop"
    install -Dm644 "$_bundle/io.github.NasirA1991.PlatinumSpoon.png" \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/io.github.NasirA1991.PlatinumSpoon.png"
    install -Dm644 "$_bundle/io.github.NasirA1991.PlatinumSpoon.metainfo.xml" \
        "$pkgdir/usr/share/metainfo/io.github.NasirA1991.PlatinumSpoon.metainfo.xml"
    install -Dm644 "$_bundle/LICENSE" \
        "$pkgdir/usr/share/licenses/platinumspoon/LICENSE"
}
