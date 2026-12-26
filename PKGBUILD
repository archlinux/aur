# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=pactui
pkgver=0.2.0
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
b2sums=('14704afbc34bb5d0618a311deb0f7c0530ac4ac83b00995885918e6776a8dd06b87187dde88efed5502af488fc2e850dd4acccf4d0d578e587ee38b561aceb56'
        '15475c236ef2445fec090fdbb33a132f3d340f11fbd77820effb001774d66a9e40861b85cb58c44390c075bdede395705aef2be49aeb0d6c74a42df571cea3f6'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "pactui-${pkgver}"   "$pkgdir/usr/bin/pactui"
    install -Dm644 "pactui-${pkgver}.1" "$pkgdir/usr/share/man/man1/pactui.1"
    install -Dm644 "LICENSE-${pkgver}"  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
