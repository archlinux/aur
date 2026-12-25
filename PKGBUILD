# Maintainer: Park Frazer <park@porkfreezer.com>

pkgname=riff-client
pkgver=26.12
pkgrel=1
pkgdesc="Native Spotify client for the GNOME desktop"
arch=('x86_64' 'armv7h' 'aarch64')
url="https://github.com/Riff-Developers/riff/"
license=('MIT')
depends=(gtk4 libadwaita alsa-lib libpulse)
makedepends=(meson ninja cmake blueprint-compiler rust git 'java-runtime-headless>=11' clang)
options=(!lto)

source=("$pkgname::git+https://github.com/Riff-Developers/riff.git#commit=dde1b84e1cfc22cfeba831d01bea09fb53a450e1")
noextract=()
sha256sums=("SKIP")
validpgpkeys=()

prepare() {
	cd "$srcdir/$pkgname"
}

build() {
	cd "$srcdir/$pkgname"
	./scripts/api/generate-spotify-api.sh
	./scripts/build.sh release --prefix /usr
}

check() {
	cd "$srcdir/$pkgname"

}

package() {
	cd "$srcdir/$pkgname"
	meson install -C target --destdir="$pkgdir/"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
