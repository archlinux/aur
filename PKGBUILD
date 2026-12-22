# Maintainer: Vniverse77
# Prebuilt MIGA desktop from the upstream release .deb. Source build: miga-messenger.
pkgname=miga-messenger-bin
_pkgname=miga-messenger
pkgver=0.10.10
pkgrel=1
pkgdesc="End-to-end encrypted messenger with no account (prebuilt binary)"
arch=('x86_64')
url="https://miga.vniverse77.com"
license=('AGPL-3.0-or-later')
depends=('webkit2gtk-4.1' 'gtk3' 'libsoup3' 'libayatana-appindicator')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip')
source=("MIGA_${pkgver}_amd64.deb::https://github.com/Vniverse77/MIGA/releases/download/v$pkgver/MIGA_${pkgver}_amd64.deb"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/Vniverse77/MIGA/v$pkgver/LICENSE")
noextract=("MIGA_${pkgver}_amd64.deb")
sha256sums=('7ec340811226748d90254563be2a771373c8e4815b8364c9a70b0fca445acbae'
            '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')

prepare() {
	mkdir -p deb data
	bsdtar -xf "MIGA_${pkgver}_amd64.deb" -C deb
	bsdtar -xf deb/data.tar.gz -C data
}

package() {
	cd data
	install -Dm755 usr/bin/miga-messenger "$pkgdir/usr/bin/miga-messenger"
	install -Dm644 usr/share/applications/MIGA.desktop "$pkgdir/usr/share/applications/miga-messenger.desktop"
	for s in 32x32 48x48 64x64 128x128 512x512; do
		install -Dm644 "usr/share/icons/hicolor/$s/apps/miga-messenger.png" \
			"$pkgdir/usr/share/icons/hicolor/$s/apps/miga-messenger.png"
	done
	install -Dm644 "usr/share/icons/hicolor/256x256@2/apps/miga-messenger.png" \
		"$pkgdir/usr/share/icons/hicolor/256x256/apps/miga-messenger.png"
	install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
