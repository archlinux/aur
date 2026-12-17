# Maintainer: Steven Cook <princeconcord at protonmail dot com>

pkgname=obs-midi-cuehand-git
_pkgname=obs-midi-cuehand
pkgver=1.0.5
pkgrel=1
_commit=da877cfe7952877018b6b2b3b65399bc88454c6d
pkgdesc="OBS Studio plugin that maps MIDI control surface faders, knobs and buttons to OBS actions"
arch=('x86_64')
url="https://git.deadhexagon.com/deadhexagon/obs-midi-cuehand"
license=('GPL-2.0-or-later')
provides=("obs-midi-cuehand=$pkgver")
conflicts=('obs-midi-cuehand')
depends=(
	"obs-studio>=33"
	"qt6-base"
	"alsa-lib"
	"glibc"
	"libgcc"
	"libstdc++"
)
makedepends=("git")
source=("$_pkgname::git+$url.git#commit=$_commit")
sha256sums=('3cbf554c488018c6195f25153f4b139e63b0e2ac93011eade358c01b3684452c')

pkgver() {
	cd "$_pkgname"
	sed -n 's/^version=//p' VERSION
}

build() {
	cd "$_pkgname"
	make PREFIX=/usr PLUGINDIR=/usr/lib/obs-modules/plugins plugin
}

package() {
	cd "$_pkgname"
	make PREFIX=/usr PLUGINDIR=/usr/lib/obs-modules/plugins DESTDIR="$pkgdir" install-plugin
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$_pkgname/"
}
