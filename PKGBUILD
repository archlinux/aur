# Maintainer: mfat <https://github.com/mfat>

pkgname=cassa
pkgver=0.6.1
pkgrel=1
pkgdesc='Manage Docker and Podman containers, locally or over SSH'
url='https://github.com/mfat/cassa'
# LGPL/MIT: the bundled gtkghostty terminal widget and libghostty-vt.
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later' 'MIT')
# Not 'any': the gtkghostty widget is compiled in, privately in /usr/lib/cassa.
arch=('x86_64' 'aarch64')
depends=('python' 'gtk4' 'libadwaita')
# zig builds libghostty-vt for the gtkghostty widget. libghostty-vt 1.0.0
# needs Zig 0.17.x; the bound turns a future Zig update into a clear
# dependency error instead of a compile failure.
makedepends=('meson' 'ninja' 'glib2' 'gobject-introspection' 'desktop-file-utils'
             'appstream' 'zig>=0.17' 'zig<0.18')
optdepends=('docker: manage the local Docker daemon'
            'podman: manage local Podman containers')
_ghostty_vt=1.0.0
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "https://release.files.ghostty.org/libghostty-vt/${_ghostty_vt}/libghostty-vt-${_ghostty_vt}.tar.gz"
        "https://release.files.ghostty.org/libghostty-vt/${_ghostty_vt}/libghostty-vt-${_ghostty_vt}-deps.tar.gz")
sha256sums=('3face5eda279f85e20c9290aa473daf6eeca7d8e5062f998207f70938da08db6'
            '4a6ef758be721923e1969e7b81b443dcc92d8dd3fb5a39600c03a8817a753676'
            '4d5ea5e448e4c7ea8fb55ccbaa8668f2a97d44f438cee831e2b7ecd162d85c29')

build() {
	# libghostty-vt, offline from its release and dependency tarballs, into a
	# prefix the gtkghostty widget builds against; meson then bundles the
	# library (and its licence) in /usr/lib/cassa.
	local _vt="${srcdir}/ghostty-vt"
	(cd "libghostty-vt-${_ghostty_vt}" &&
		ZIG_GLOBAL_CACHE_DIR="${srcdir}/zig-cache" zig build --prefix "${_vt}" \
			--system "${srcdir}/libghostty-vt-${_ghostty_vt}-deps" \
			-Doptimize=ReleaseFast -Dcpu=baseline -Dstrip=true)
	install -Dm644 "libghostty-vt-${_ghostty_vt}/LICENSE" "${_vt}/share/licenses/libghostty-vt/LICENSE"
	install -Dm644 "libghostty-vt-${_ghostty_vt}/deps/libghostty-vt-third-party.json" \
		"${_vt}/share/licenses/libghostty-vt/third-party.json"

	# enabled: fail here rather than quietly ship without the terminal.
	PKG_CONFIG_PATH="${_vt}/lib/pkgconfig" arch-meson "${pkgname}-${pkgver}" build \
		-Dgtkghostty=enabled
	meson compile -C build
}

check() {
	# Validates the .desktop entry and the AppStream metainfo.
	meson test -C build --print-errorlogs
}

package() {
	depends+=('python-gobject' 'libsecret' 'openssh')
	meson install -C build --destdir "${pkgdir}"
	# The private widget's unversioned link is a development file.
	rm -f "${pkgdir}/usr/lib/cassa/libgtkghostty-1.so"
	install -Dm644 "${pkgname}-${pkgver}/NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
	install -Dm644 "${pkgname}-${pkgver}/subprojects/gtkghostty/NOTICE" \
		"${pkgdir}/usr/share/licenses/${pkgname}/gtkghostty-NOTICE"
}
