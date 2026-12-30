# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=pactui
pkgver=0.2.3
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
b2sums=('d8dd67cecbfc1d79eecf70f11f7211d3c3205ce1edd38b60d199f1412cdbad63ebc3e64f32102eb24a76a8616539e308a8817a115976edb18f4f1e0e7258e3df'
        'b71a669c23e8723d45347c9dbb4ec29cad1cf01476770e81b9108d94fbbeaffd688a6b62926e3a670743140a4021769441df4ab62f43e376083f4fb0b8ca53c2'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "pactui-${pkgver}"   "$pkgdir/usr/bin/pactui"
    install -Dm644 "pactui-${pkgver}.1" "$pkgdir/usr/share/man/man1/pactui.1"
    install -Dm644 "LICENSE-${pkgver}"  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
