# Maintainer: Joan Bruguera Micó <joanbrugueram@gmail.com>
pkgname=moc-fluidsynth-plugin
pkgver=0.0.8
pkgrel=2
pkgdesc="Plugin for playing MIDI files with FluidSynth using the MOC (Music on Console) player."
arch=(x86_64)
url="https://github.com/joanbm/$pkgname"
license=('GPL-2.0-or-later')
depends=(moc fluidsynth libsmf)
install=install.sh

source=("https://github.com/joanbm/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=(5fd8f8d90aa1f3261024e9399d996e8c8566071f2fe10e05740c62241a0867a8)

build() {
	cd "$pkgname-$pkgver"
	make
}

package() {
	cd "$pkgname-$pkgver"
	mkdir -p "$pkgdir/usr/lib/moc/decoder_plugins"
	make MOC_PLUGINS_DIR="$pkgdir/usr/lib/moc/decoder_plugins" install
}
