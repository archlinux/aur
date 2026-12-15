# Maintainer: Marko Zivic <marko.b.zivic@gmail.com>
pkgname=donacord-gui-git
pkgver=1.6.1
pkgrel=1
pkgdesc="The most feature rich Discord/Fluxer/Spacebar TUI client. Windowed 'GUI' version using GTK3."
arch=('any')
url="https://github.com/sparklost/donacord"
license=('LicenseRef-SparkLost')
provides=('donacord')
conflicts=('donacord')
depends=('gtk3')
makedepends=('python>=3.12' 'uv' 'git' 'clang' 'patchelf' 'wget' 'libgirepository')
optdepends=('xclip: clipboard support on X11'
            'wl-clipboard: clipboard support on Wayland'
            'aspell: spellchecking'
            'yt-dlp: youtube support'
            'mpv: youtube in native player')
source=("git+$url.git")
sha256sums=('SKIP')
options=(!strip)

pkgver() {
  cd donacord
  git describe --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	cd donacord
	python build.py --toggle-windowed
	python build.py --clean-uv --level=FULL --nuitka --custom-python
}

package() {
	cd donacord
	install -Dm755 ./dist/donacord-gui "$pkgdir/usr/bin/donacord"
	install -dm755 "$pkgdir/usr/share/doc/$pkgname"
	install -Dm644 ./docs/*.md "$pkgdir/usr/share/doc/$pkgname/"
	install -Dm644 ./README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	install -Dm644 ./LICENSE "$pkgdir/usr/share/licenses/donacord/LICENSE"
	install -Dm644 ./tools/com.sparklost.donacord.desktop "$pkgdir/usr/share/applications/com.sparklost.donacord.desktop"
    install -Dm644 ./tools/icons/donacord.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.sparklost.donacord.svg"
}
