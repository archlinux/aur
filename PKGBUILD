# Maintainer: Athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=tmplayer-bin
_appname=tmplayer
_appid=io.github.dracu_lah.TMPlayer
_upstream_url=https://github.com/dracu-lah/TMPlayer
_distname=TMPlayer
_linux_arch_x86_64=x64
_asset_ext=tar.xz
pkgver=1.29.18
pkgrel=1
pkgdesc="Stream the videos in your Telegram chats (unofficial client) (prebuilt binary)"
arch=('x86_64')
url="https://tmplayer.org"
license=('GPL-3.0-or-later')
depends=('alsa-lib' 'fontconfig' 'glibc>=2.35' 'hicolor-icon-theme' 'libgcc' 'libglvnd'
         'libpulse' 'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst' 'openssl'
         'vulkan-icd-loader' 'zlib')
provides=('tmplayer')
conflicts=('tmplayer')
options=('!strip' '!debug')
source_x86_64=("$_distname-$pkgver-linux-x64.tar.xz::https://github.com/dracu-lah/TMPlayer/releases/download/v${pkgver}/$_distname-$pkgver-linux-x64.tar.xz")
sha256sums_x86_64=('ac9fb5e0101134a5fc5cfb053de526b567678d90e32cd7dc5b7600fe4bd8d1f8')

package() {
	cd "$srcdir/$_distname-$pkgver"
	install -dm755 "$pkgdir/opt/tmplayer"
	# lib/ carries xwayland-satellite (MPL-2.0) in lib/satellite.
	cp -a bin lib "$pkgdir/opt/tmplayer/"
	install -dm755 "$pkgdir/usr/bin"
	# The start script gives the app its class archive; tarballs up to 1.29.12 have none.
	local start=TMPlayer
	[ -x bin/tmplayer-start ] && start=tmplayer-start
	ln -s "/opt/tmplayer/bin/${start}" "$pkgdir/usr/bin/tmplayer"
	install -Dm644 "share/applications/${_appid}.desktop" "$pkgdir/usr/share/applications/${_appid}.desktop"
	install -Dm644 "share/metainfo/${_appid}.metainfo.xml" "$pkgdir/usr/share/metainfo/${_appid}.metainfo.xml"
	cp -a share/icons "$pkgdir/usr/share/"
	install -Dm644 share/doc/tmplayer/copyright "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 -t "$pkgdir/usr/share/licenses/${pkgname}/" \
		share/doc/tmplayer/LICENSE-OPENSSL-EXCEPTION.md share/doc/tmplayer/THIRD_PARTY_NOTICES.md \
		share/doc/tmplayer/LICENSE-xwayland-satellite-MPL-2.0.txt share/doc/tmplayer/SOURCE-xwayland-satellite.txt
}
