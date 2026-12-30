# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=pactui
pkgver=0.2.2
pkgrel=1
pkgdesc="Terminal UI for pacman that can also run old package versions, from the repos and the AUR"
arch=(any)
url="https://gitlab.com/bullbytes/pactui"
license=(AGPL-3.0-or-later)
depends=(python pacman pacman-contrib libarchive)
optdepends=('distrobox: run old package versions'
            'podman: run old package versions'
            'git: AUR packages and their old versions'
            'base-devel: install packages from the AUR'
            'less: review AUR build files')
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
_raw="https://gitlab.com/bullbytes/pactui/-/raw/v${pkgver}"
source=(
    "pactui-${pkgver}::${_raw}/pactui"
    "pactui-${pkgver}.1::${_raw}/man/pactui.1"
    "LICENSE-${pkgver}::${_raw}/LICENSE"
)
b2sums=('8d813d80c0a060960d3b84dc2c688a078fc6edd62cb3ecf3443369b083159ce59fc20f3043d93ff42994761cc07a63a8139ad56517c201f6fbf96a45fcdd5e16'
        '66841ba503c5e9f59f5cf1c951d1626d46a6bd26ccd883e642fb1cf3a3a09e343abf42865dca80fe3b9f5e63198b30771500fc93d6a69bd6209de5f97ac8d64d'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "pactui-${pkgver}"   "$pkgdir/usr/bin/pactui"
    install -Dm644 "pactui-${pkgver}.1" "$pkgdir/usr/share/man/man1/pactui.1"
    install -Dm644 "LICENSE-${pkgver}"  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
