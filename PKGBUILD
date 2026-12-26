# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=pactui
pkgver=0.1.0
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
b2sums=('3b6e8b8c1c188bcaffdd2ea4b0312ee5c7cbee766f270725c453116e412dd75f085767189bcd1ee7d737bd829015784ee7d8eb610cb03672514c1422c719a40a'
        '4741b217f2fd804191bc698d3e721bb997bcf632058989b3fcc19788b4b2b6518058dd74daad6ae2924347c6d98cafce57e3b6593adf0c946136cca367f785ea'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "pactui-${pkgver}"   "$pkgdir/usr/bin/pactui"
    install -Dm644 "pactui-${pkgver}.1" "$pkgdir/usr/share/man/man1/pactui.1"
    install -Dm644 "LICENSE-${pkgver}"  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
