# Maintainer: Vniverse77
pkgname=v77-remote-desktop-bin
_pkgname=v77-remote-desktop
pkgver=0.4.4
pkgrel=1
pkgdesc="V77 Remote desktop app: control Claude Code sessions from your Linux desktop (prebuilt, bundled Java runtime)"
arch=('x86_64')
url="https://github.com/Vniverse77/v77-remote"
license=('MIT')
depends=('glibc' 'zlib' 'freetype2' 'alsa-lib' 'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst' 'xdg-utils')
optdepends=('v77-remote-bin: local daemon the desktop app can pair with'
            'tailscale: network used to reach a remote daemon')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip')
install=$pkgname.install
source=("$_pkgname-$pkgver-linux-x86_64.deb::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.deb"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/Vniverse77/v77-remote/v$pkgver/LICENSE"
        "$_pkgname.desktop")
noextract=("$_pkgname-$pkgver-linux-x86_64.deb")
sha256sums=('0ffae67fe9d1bb986c52d6be116b2a9a9986ef14bb0048c10de3af450054756b'
            '9ba121ce0fa96978f81738716b59bf942a45c0cb45546d8fca9f1916a29dc315'
            'f8e112f34ee5b738cf0d07924205dc6dcc73541d4c9f803b278a0066b2b59691')

package() {
	# A .deb is an ar archive; its payload is data.tar.zst (installs under /opt/v77-remote-desktop).
	bsdtar -xf "$srcdir/$_pkgname-$pkgver-linux-x86_64.deb" -C "$srcdir" data.tar.zst
	bsdtar -xf "$srcdir/data.tar.zst" -C "$pkgdir" --no-same-owner ./opt

	# Launcher has a space in its name ("V77 Remote"); expose a clean command.
	install -d "$pkgdir/usr/bin"
	ln -s "/opt/$_pkgname/bin/V77 Remote" "$pkgdir/usr/bin/v77-remote-desktop"

	install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
	install -Dm644 "$pkgdir/opt/$_pkgname/lib/V77 Remote.png" \
		"$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
	install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
