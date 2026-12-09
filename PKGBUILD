# Maintainer: Vniverse77
pkgname=v77-remote-desktop-bin
_pkgname=v77-remote-desktop
pkgver=0.4.0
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
# TODO: pin the real sha256 sums at release time (run `updpkgsums` once the v$pkgver assets are published).
sha256sums=('SKIP'
            'SKIP'
            'SKIP')

package() {
	# A .deb is an ar archive; its payload is data.tar.* (installs under /opt/v77-remote-desktop).
	bsdtar -xf "$srcdir/$_pkgname-$pkgver-linux-x86_64.deb" -C "$srcdir" data.tar.xz
	bsdtar -xf "$srcdir/data.tar.xz" -C "$pkgdir" --no-same-owner ./opt

	# Launcher has a space in its name ("V77 Remote"); expose a clean command.
	install -d "$pkgdir/usr/bin"
	ln -s "/opt/$_pkgname/bin/V77 Remote" "$pkgdir/usr/bin/v77-remote-desktop"

	install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
	install -Dm644 "$pkgdir/opt/$_pkgname/lib/V77 Remote.png" \
		"$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
	install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
