# Maintainer: taotieren <admin@taotieren.com>
# Contributor: madmurphy <madmurphy333 at gmail.com>

pkgname=proot-git
pkgver=5.5.0+r0+g25dc6a3
pkgrel=1
pkgdesc='chroot, mount --bind, and binfmt_misc without privilege/setup'
arch=($CARCH)
url='http://proot.me'
license=('GPL-2.0-or-later')
provides=('proot')
conflicts=('proot' 'proot-bin')
depends=('talloc')
makedepends=(
	'git'
	'python-docutils' 
	'libxslt'
)
source=("${pkgname}::git+https://github.com/proot-me/PRoot.git")
sha1sums=('SKIP')

pkgver() {
    cd "${srcdir}/${pkgname}"
    (
        set -o pipefail
        git describe --long --tag --abbrev=7 2>/dev/null | sed 's/^v//g;s/\([^-]*-g\)/r\1/;s/-/+/g' ||
            printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    )
}

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
	make -C "${srcdir}/${pkgname}/src" -f GNUmakefile WITHOUT_PYTHON=1
	ln -sf ../../CHANGELOG.rst "${srcdir}/${pkgname}/doc/proot/changelog.rst"
	ln -sf ../../CHANGELOG.rst "${srcdir}/${pkgname}/doc/care/changelog.rst"
	make -C "${srcdir}/${pkgname}/doc" -f GNUmakefile
}

package() {
	cd "${srcdir}/${pkgname}"

	make -C "${srcdir}/${pkgname}/src" -f GNUmakefile \
		WITHOUT_PYTHON=1 PREFIX=/usr DESTDIR="${pkgdir}" install
	
	install -Dm644 "doc/proot/man.1" "${pkgdir}/usr/share/man/man1/proot.1"
	install -Dm644 -t "${pkgdir}/usr/share/doc/proot" \
		doc/proot/{changelog.rst,index.html,manual.rst}
	install -Dm644 -t "${pkgdir}/usr/share/doc/proot/stylesheets" doc/proot/stylesheets/*
	install -Dm644 "COPYING" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
