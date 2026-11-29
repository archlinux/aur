# Maintainer: Awalon <git at awalon dot de>

pkgname='beautybeam-icon-theme-git'
_pkgname='BeautyBeam'
pkgver=1.1
pkgrel=1
pkgdesc="A colorful gradient icon theme for KDE Plasma, designed for dark themes."
arch=(any)
url='https://github.com/pdkellerman/BeautyBeam'
license=(AGPL-3.0-only Apache-2.0 CC-BY-3.0 CC-BY-4.0 CC-BY-SA-2.0 CC-BY-SA-3.0 CC-BY-SA-4.0 CC0-1.0 GPL2-only GPL2-or-later GPL3-only GPL3-or-later ISC LGPL2.1-or-later LGPL3-only LGPL3-or-later MIT OFL1.1)
depends=('gtk-update-icon-cache')
makedepends=('git')
options=(!strip !emptydirs)
source=("$pkgname::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
	cd "$pkgname"
	tag="$(git describe --exact-match --tags)"
	tag="${tag/v}"
	[ -z "${tag}" ] && tag="$(TZ=UTC0 git show --no-patch --format="%ad.%h" --date="format:%Y.%m.%d" HEAD)"
	printf "%s" "$tag"
}

prepare() {
	# remove invalid files (with spaces), which will break gtk-update-icon-cache
	find . -iname '* *' -delete
	find . -type f -iname ".directory" -delete

    find . -type f -exec chmod 644 {} \;
    find . -type d -exec chmod 755 {} \;
}

package() {
    _move=(16x16 48x48 scalable index.theme)

	install -d "$pkgdir/usr/share/icons/$_pkgname"
    for i in "${_move[@]}"; do
        cp -r "${srcdir}/${pkgname}/${i}" "${pkgdir}/usr/share/icons/$_pkgname"
    done

    install -d "${pkgdir}/usr/share/licenses/$_pkgname"
    cp -r "${srcdir}/${pkgname}/Licenses/"* "${pkgdir}/usr/share/licenses/$_pkgname/"

    install -Dm644 "${srcdir}/${pkgname}/Credits.md" "${pkgdir}/usr/share/licenses/$_pkgname/CREDITS.md"
    install -Dm644 "${srcdir}/${pkgname}/Readme.md"  "${pkgdir}/usr/share/licenses/$_pkgname/README.md"
}
