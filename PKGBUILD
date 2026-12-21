# Maintainer: malkiii
# Based on the pavucontrol-compact-git PKGBUILD by Peter Mattern

_pkgname=pavucontrol
pkgname=$_pkgname-compact-ng-git
pkgver=6.3.0.g7bb6ed4
pkgrel=1
pkgdesc="A GTK volume control for PulseAudio. Compact fork, GTK4 next generation."
arch=("i686" "x86_64")
url="https://github.com/mxmilkiib/pavucontrol-compact"
license=("GPL")
depends=("gtkmm-4.0" "libpulse" "json-glib" "libcanberra")
optdepends=("pulseaudio" "pipewire-pulse")
makedepends=("git" "meson" "lynx")
provides=("$_pkgname" "$_pkgname-git" "$pkgname")
conflicts=("$_pkgname" "$_pkgname-git" "$pkgname")
source=("$_pkgname::git+https://github.com/mxmilkiib/pavucontrol-compact.git#branch=compact-ui-updated")
sha256sums=("SKIP")

pkgver() {
	cd "$srcdir/$_pkgname"
	( set -o pipefail
	  git describe --long --tags 2>/dev/null | sed 's/^v//;s/-/./g' ||
	  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
	)
}

build() {
	cd "$_pkgname"
	arch-meson build
	meson compile -C build
}

package() {
	cd "$_pkgname"
	meson install -C build --destdir "$pkgdir"
}
