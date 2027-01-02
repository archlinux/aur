# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-text-editor
pkgver=26.12.0.1
pkgrel=1
pkgdesc='SonicDE text editors (Kate and KWrite) with plugins'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-text-editor'
license=(
	'CC0-1.0'
	'GFDL-1.2-no-invariants-or-later'
	'GPL-2.0-or-later'
	'GPL-3.0-or-later'
	'LGPL-2.0-only'
	'LGPL-2.0-or-later'
	'LicenseRef-Public-Domain'
	'MIT'
)
depends=(
	'bash'
	'glibc'
	'gpgmepp'
	'kdsingleapplication'
	'libstdc++'
	'qt6-base'
	'qt6-declarative'
	'qtkeychain-qt6'
	'sonic-frameworks-addons-downloader'
	'sonic-frameworks-app-info'
	'sonic-frameworks-archive'
	'sonic-frameworks-autocomplete'
	'sonic-frameworks-bookmarks'
	'sonic-frameworks-color-scheme'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-dbus'
	'sonic-frameworks-gui-addons'
	'sonic-frameworks-icon-themes'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-io'
	'sonic-frameworks-logging'
	'sonic-frameworks-settings'
	'sonic-frameworks-settings-ui'
	'sonic-frameworks-syntax-highlighting'
	'sonic-frameworks-text-editor'
	'sonic-frameworks-ui-components'
	'sonic-frameworks-user-feedback'
	'sonic-frameworks-widgets-addons'
	'sonic-frameworks-windowsystem'
	'sonic-frameworks-xml-gui'
)
makedepends=(
	'sonic-frameworks-cmake-modules'
	'sonic-frameworks-doctools'
)
optdepends=(
	'ctags: CTags plugin'
	'gdb: debugger plugin'
	'git: Git integration and git-blame plugin'
	'markdownpart: Markdown preview'
	'sonic-frameworks-io-extras: SFTP deployment support'
	'sonic-terminal: open a terminal in Kate'
	'svgpart: SVG preview'
)
provides=(
	'kate'
	'kwrite'
)
conflicts=(
	'kate'
	'kwrite'
)
groups=(
	'sonicde-applications'
	'sonicde-utilities'
)
source=(
	"$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz"
	'NOTICES.txt'
)
sha256sums=(
	'3ed6f2d53d61a1e7ff5fe2674c6925d66b7708592120f21f123379a6f07fdb34'
	'6e2fbe3cbf3611a837d0bf5273375374ba5b08858e81be2f3d59fb3386923dba'
)

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build

	install -Dm644 "$pkgname-$pkgver/LICENSES/MIT.txt" \
		"$pkgname-$pkgver/3rdparty/rbql/rbql-LICENSE" \
		"$srcdir/NOTICES.txt" \
		-t "$pkgdir/usr/share/licenses/$pkgname/"
}
