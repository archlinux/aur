# Maintainer: Andreas Baumann <mail at andreasbaumann dot cc>
pkgname=cssh
pkgver=0.0.1.r36.gf66584f
pkgrel=2
_commit=f66584f1cd1823a76b8a2dc8b053f5ecc6422b33
pkgdesc="Cluster Secure Shell/Copy based on libssh, for managing clusters in parallel"
arch=('i486' 'i686' 'pentium4' 'x86_64' 'armv6h' 'armv7h' 'aarch64')
url="https://git.andreasbaumann.cc/cgit/cssh/"
license=('GPL-3.0-or-later')
depends=('libssh' 'ncurses')
makedepends=('git' 'cmake' 'gengetopt')
checkdepends=('openssh' 'inetutils')
provides=('cscp')
source=("git+https://git.andreasbaumann.cc/cgit/cssh#commit=${_commit}")
sha256sums=('a76f638e339f51913208ebb1a12dcba3aacddffa8eb32b57a817cec8e9492d32')
# armv6h: makepkg 6.0 can't checksum git sources, the commit hash still pins it
if [ "${CARCH}" = "armv6h" ]; then
	sha256sums=('SKIP')
fi

pkgver() {
	cd "$pkgname"
	git describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	cmake -B build -S "$pkgname" \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_BUILD_TYPE=Release
	cmake --build build
}

check() {
	# libssh ignores $HOME when looking for keys, so offer a throwaway one through a private agent.
	rm -f "$srcdir/test_key" "$srcdir/test_key.pub"
	ssh-keygen -q -t rsa -b 2048 -N "" -f "$srcdir/test_key"
	local agentdir=$(mktemp -d)
	ssh-agent -a "$agentdir/socket" sh -c 'ssh-add -q "$1" && ctest --test-dir build --output-on-failure' sh "$srcdir/test_key"
	rm -rf "$agentdir"
}

package() {
	DESTDIR="$pkgdir" cmake --install build

	install -Dm644 "$pkgname/man/cssh.1" "$pkgdir/usr/share/man/man1/cssh.1"
	install -Dm644 "$pkgname/man/cscp.1" "$pkgdir/usr/share/man/man1/cscp.1"

	install -Dm644 "$pkgname/COPYING" "$pkgdir/usr/share/licenses/$pkgname/COPYING"
}
