# Maintainer: Anatoly Porshnyov <povly19995 (at) gmail (dot) com>
# Шаблон живёт в packaging/aur/ репозитория povlyStream и публикуется в AUR
# как povly-stream-bin (см. packaging/aur/README.md). pkgver/sha256 при
# релизах подставляет packaging/aur/publish.sh; первая подача — вручную.

pkgname=povly-stream-v4-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Multichat for streamers (x86-64-v4: AVX-512, CachyOS-style prebuilt binary)"
arch=('x86_64')
url="https://github.com/povly/povlyStream"
license=('GPL3')
conflicts=('povly-stream-bin')
provides=('povly-stream')
depends=('libx11' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'openssl')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/povly-stream-linux-amd64-v4.tar.gz")
sha256sums=('d361eed6f0b853b3b96c3cc0c7b08232d329461801daccd0ba0a16b879c4630e')

package() {
	install -Dm755 povly-stream-linux-amd64-v4/povly-stream \
		"$pkgdir/usr/bin/povly-stream"
	install -Dm644 povly-stream-linux-amd64-v4/themes/*.json \
		-t "$pkgdir/usr/share/povly-stream/themes"
	install -Dm644 povly-stream-linux-amd64-v4/povly-stream.desktop \
		"$pkgdir/usr/share/applications/povly-stream.desktop"
	install -Dm644 povly-stream-linux-amd64-v4/povly-stream-256.png \
		"$pkgdir/usr/share/icons/hicolor/256x256/apps/povly-stream.png"
	install -Dm644 povly-stream-linux-amd64-v4/povly-stream-128.png \
		"$pkgdir/usr/share/icons/hicolor/128x128/apps/povly-stream.png"
	install -Dm644 povly-stream-linux-amd64-v4/io.github.PovlyStream.PovlyStream.metainfo.xml \
		"$pkgdir/usr/share/metainfo/io.github.PovlyStream.PovlyStream.metainfo.xml"
}
