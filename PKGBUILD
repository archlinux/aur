# Maintainer: Scott <158021536+nathawatc@users.noreply.github.com>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=howdy-next-git
pkgver=3.5.1.r1.gb000dd3
pkgrel=1
pkgdesc="Modern C++ reimplementation of Howdy facial authentication on Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/nathawatc/howdy-next"
license=('GPL-3.0-or-later')
depends=(
	'curl>=7.85.0'
	'glibc>=2.36'
	'libevdev'
	'libgcc'
	'libinih>=59'
	'libstdc++'
	'openssl'
	'opencv>=5.0.0'
	'pam'
	'qt6-base'
	'yyjson>=0.12.0'
)
makedepends=(
	'cmake>=3.31'
	'git'
)
optdepends=(
	'linux-enable-ir-emitter: Enables infrared cameras that are not directly enabled out-of-the-box'
)
provides=(
	'howdy'
	"howdy-next=${pkgver}"
)
conflicts=(
	'howdy'
	'howdy-next'
)
backup=('etc/howdy/config.ini')
install=howdy-next.install

source=(
	"git+${url}.git"
	"polkit-agent-helper-howdy.conf"
)
b2sums=(
	'SKIP'
	'ac6c1a82d6b4a00e4d518ad49592d5eb0aa4590e6c584328230fe875af0604b56861235cfbf9cd8a93bc9f1130eafb02392705cfa3a247770eb013da8576922b'
)

pkgver() {
	cd "$srcdir/howdy-next"

	local description count
	description=$(git describe --long --tags --match 'v[0-9]*' --abbrev=7 --always) || return
	if [[ $description == v* ]]; then
		sed -E 's/^v//;s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/;s/-/./g' <<< "$description"
	else
		count=$(git rev-list --count HEAD) || return
		printf 'r%s.%s\n' "$count" "$description"
	fi
}

build() {
	cmake --fresh \
		-S "$srcdir/howdy-next" \
		-B "$srcdir/build" \
		-DBUILD_TESTING="${CHECKFUNC:-1}" \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_INSTALL_LIBDIR=lib \
		-DCMAKE_INSTALL_LIBEXECDIR=lib \
		-DHOWDY_USE_CCACHE=OFF \
		-DHOWDY_LICENSES_INSTALL_DIR="share/licenses/$pkgname"

	cmake --build "$srcdir/build"
}

check() {
	cd "$srcdir/howdy-next"

	ctest \
		--preset release \
		--test-dir "$srcdir/build" \
		--no-tests=error
}

package() {
	DESTDIR="$pkgdir" cmake --install "$srcdir/build"

	# Arch provides GPL-3.0-or-later through the licenses package.
	rm "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

	# Relax polkit-agent-helper sandbox directives required by Howdy,
	# as recommended by polkit (see polkit-agent-helper(8)).
	install -Dm644 "$srcdir/polkit-agent-helper-howdy.conf" \
		"$pkgdir/usr/lib/systemd/system/polkit-agent-helper@.service.d/10-howdy.conf"
}
