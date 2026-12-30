# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=pactui
pkgver=0.2.1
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
b2sums=('7f7312ce6b7fcbda36426185cd25b7a4c5214d85b382642c529f5a9372bea985900d89234e778fad10787e7943c3acb13ac582f1c4fa4597a430f4dc00304200'
        '25a29e647f1f30325fd69befdfa58540b55adf1e5b7b595367a2d1894781f57a91992c0d5582f503f12257d723975efc0dcadef7a27d6cdde26303da5f420225'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "pactui-${pkgver}"   "$pkgdir/usr/bin/pactui"
    install -Dm644 "pactui-${pkgver}.1" "$pkgdir/usr/share/man/man1/pactui.1"
    install -Dm644 "LICENSE-${pkgver}"  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
