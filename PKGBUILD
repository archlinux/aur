# Maintainer: Vniverse77
pkgname=v77-remote-bin
_pkgname=v77-remote
pkgver=0.4.4
pkgrel=1
pkgdesc="Control Claude Code from your phone over Tailscale (prebuilt daemon with bundled Java runtime)"
arch=('x86_64')
url="https://github.com/Vniverse77/v77-remote"
license=('MIT')
depends=('glibc' 'zlib' 'freetype2' 'alsa-lib' 'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst')
optdepends=('tailscale: network the phone app connects through (required in practice)'
            'claude-code: backend driven by the daemon')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip')
install=$pkgname.install
source=("$_pkgname-daemon-v$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-daemon-v$pkgver-linux-x86_64.tar.gz"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/Vniverse77/$_pkgname/v$pkgver/LICENSE"
        "$_pkgname.service")
noextract=("$_pkgname-daemon-v$pkgver-linux-x86_64.tar.gz")
sha256sums=('abb6a4935639f9f6c658a76b69b994fb092323229cc08965363c8069bb090b6d'
            '9ba121ce0fa96978f81738716b59bf942a45c0cb45546d8fca9f1916a29dc315'
            '40802d4d32cb0722e97572160a608700a177bf62cdf44a536da9a324d0185348')

package() {
	install -d "$pkgdir/opt/$_pkgname"
	bsdtar -xf "$srcdir/$_pkgname-daemon-v$pkgver-linux-x86_64.tar.gz" \
		-C "$pkgdir/opt/$_pkgname" --strip-components=1 --no-same-owner

	install -d "$pkgdir/usr/bin"
	ln -s "/opt/$_pkgname/bin/$_pkgname-daemon" "$pkgdir/usr/bin/$_pkgname-daemon"
	ln -s "/opt/$_pkgname/bin/$_pkgname-daemon" "$pkgdir/usr/bin/$_pkgname"

	install -Dm644 "$srcdir/$_pkgname.service" "$pkgdir/usr/lib/systemd/user/$_pkgname.service"
	install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
