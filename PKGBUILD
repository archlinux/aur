# Maintainer: Yakov Till <yakov.till@gmail.com>
# Contributor: Nissar Chababy <funilrys at outlook dot com>
# Contributor: Frederic Bezies <fredbezies at gmail dot com>
# Contributor: Adria Arrufat <swiftscythe at gmail _dot_com>

pkgname=cronopete
pkgver=5.3.0
pkgrel=1
pkgdesc="A graphical backup utility based on Apple Time Machine idea."
arch=('x86_64')
url="https://gitlab.com/rastersoft/${pkgname}"
license=('GPL-3.0-or-later')
# sshpass is a runtime requirement, not a build artifact: meson requires it at
# configure time, and the rsync backend spawns it to feed the ssh password.
depends=('gtk3' 'libayatana-appindicator' 'libgee' 'libnotify' 'rsync' 'sshpass' 'udisks2')
makedepends=('gettext' 'intltool' 'meson' 'vala')
source=("${pkgname}-${pkgver}.tar.gz::https://gitlab.com/rastersoft/${pkgname}/-/archive/${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha512sums=('19e8b3c03bffe74aa46c825005de28897dc6a5d2aacd4b1f05c511e4613a5d8dd000656c61ee2b01b33018e24ca276aaccdfe22a763b050eed6873f0f8450f7d')

latestver() {
    git ls-remote --refs --tags "${url}.git" |
        cut -d/ -f3 |
        sed -nE '/^[0-9]+(\.[0-9]+)*$/p' |
        sort -V |
        sed -n '$p'
}

build() {
    local meson_options=(
        --prefix /usr
        --buildtype release
    )

    rm -rf build
    meson setup build "${srcdir}/${pkgname}-${pkgver}" "${meson_options[@]}"
    meson compile -C build
}

package() {
    DESTDIR="$pkgdir" meson install -C build
    install -Dm644 "$srcdir/${pkgname}-${pkgver}/COPYING" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
