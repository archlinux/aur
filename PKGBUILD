# Maintainer: Utkan Güngördü <utkan@freeconsole.org>

pkgname=gomics-git
_pkgname=gomics
pkgver=1.0.0.r0.g03880cc
pkgrel=1
pkgdesc="A lightweight and free comic viewer"
url="https://github.com/salviati/gomics"
license=('GPL-3.0-or-later AND LicenseRef-CC-BY-NC-SA-2.1')
depends=('qt6-base' 'qt6-svg' 'qt6-imageformats' 'hicolor-icon-theme')
makedepends=('git' 'go')
conflicts=('gomics')
provides=('gomics')
arch=('i686' 'x86_64')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')
optdepends=(
  'kimageformats: additional image format support (AVIF, JPEG XL, ...)'
)

pkgver() {
    cd "${srcdir}/${_pkgname}"
  ( set -o pipefail
    git describe --long --tags 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  )
}


prepare() {
	export GOPATH="${srcdir}"
	cd "${srcdir}/${_pkgname}"
	go mod download -modcacherw
}

build() {
	export GOPATH="${srcdir}"
	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	export CGO_LDFLAGS="${LDFLAGS}"
	export CGO_ENABLED=1
	cd "${srcdir}/${_pkgname}"

	local build_date git_revision
	build_date=$(date -u -d "@${SOURCE_DATE_EPOCH}" +%Y%m%d)
	git_revision=$(git rev-parse HEAD)
	go build -trimpath -buildmode=pie -mod=readonly -modcacherw \
		-ldflags="-linkmode=external -X main.buildDate=${build_date} -X main.gitVersion=${git_revision}" \
		-o gomics .
}

package() {
	cd "${srcdir}/${_pkgname}"
	install -Dm755 gomics "${pkgdir}/usr/bin/gomics"
	install -Dm644 gomics.desktop "${pkgdir}/usr/share/applications/gomics.desktop"
	install -Dm644 icon.png "${pkgdir}/usr/share/icons/hicolor/64x64/apps/gomics.png"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
