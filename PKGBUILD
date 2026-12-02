# Maintainer: Rubin Simons <me@rubin55.org>

# Workaround recent user-agent block..
DLAGENTS=('https::/usr/bin/curl -qgb "" -fLC - --retry 3 --user-agent Mozilla --retry-delay 3 -o %o %u')

pkgname=passmark-performancetest-bin
pkgver=12.0.17545
pkgrel=1
pkgdesc="PassMark PerformanceTest Linux - Fast, easy to use, Linux system speed testing and benchmarking."
arch=('x86_64')
url="https://www.passmark.com/products/pt_linux/"
license=('LicenseRef-PassMark')
depends=('curl' 'dbus' 'fontconfig' 'freetype2' 'glib2' 'glibc' 'glibmm-2.68'
	'gtk4' 'gtkmm-4.0' 'libgcc' 'libpng' 'libsigc++-3.0' 'libstdc++' 'libx11'
	'libxcb' 'libxext' 'libxfixes' 'libxrender' 'pango' 'pixman'
	'util-linux-libs' 'vulkan-icd-loader' 'wayland' 'webkitgtk-6.0' 'zlib')
optdepends=('dmidecode: memory module details'
	'libva: video benchmark hardware decoding'
	'libvdpau: video benchmark hardware decoding'
	'ocl-icd: OpenCL benchmarks'
	'pciutils: GPU details fallback')
source=("$pkgname-$pkgver.deb::https://www.passmark.com/downloads/PerformanceTest_Linux_x86-64.deb"
	'passmark-performancetest.sh'
	'passmark-performancetest.tmpfiles'
	'passmark-lsblk.sh'
	'webkit-fixes.c'
	'font-fix.c')
sha256sums=('51d1c6774228f81cf9d9dba0c0a90d7756f3059cd5567e1f185d92ee6b226001'
            '011f353c78bc64c461404e3b87b49c639e8cadf6cbc7affb60248558c8e0839d'
            'c38c3b67f0ddad80be18e7d0ba18732dc6331f61be88d686211752486a17ddaf'
            '78116b58bc2bbbca45e70b6a28fb92f026fc548d96f014688c0cf742f2ba40b7'
            'e759c0f4844c06a2b8aba9efe32c4d4aa367d6278ee2b812e3912f55a01e124c'
            'a58f39c4a6d56563a38d8ca5f030eec758a601c4fb543fa4de62fb48ffabf42d')

prepare() {
	bsdtar -xf data.tar.gz
}

build() {
	gcc $CPPFLAGS $CFLAGS $LDFLAGS -shared -fPIC -o webkit-fixes.so webkit-fixes.c \
		$(pkg-config --cflags --libs webkitgtk-6.0)
	gcc $CPPFLAGS $CFLAGS $LDFLAGS -shared -fPIC -o font-fix.so font-fix.c \
		$(pkg-config --cflags --libs fontconfig freetype2)
}

package() {
	local _app="$pkgdir/opt/passmark-performancetest"
	local _lib="$pkgdir/usr/lib/passmark-performancetest"

	# Read-only install; user data goes to the XDG dirs
	install -d "$_app"
	cp -r --no-preserve=ownership usr/local/share/PerformanceTest_V12/. "$_app/"
	install -Dm644 -t "$_app" var/lib/PassMark/PerformanceTest12/userinfo12.dat

	# Space Battle writes its result beside itself; keep it in /var/lib
	ln -s /var/lib/PassMark/PerformanceTest12/PT_SpaceBattleResults.txt \
		"$_app/BinaryPackages/00000242_PT_Unity_x86-64_linux/PT_SpaceBattleResults.txt"

	# Our fixes; /usr is also visible inside the WebKit sandbox
	install -Dm755 -t "$_lib" webkit-fixes.so font-fix.so
	install -Dm755 passmark-lsblk.sh "$_lib/bin/lsblk"

	install -Dm755 passmark-performancetest.sh "$pkgdir/usr/bin/passmark-performancetest"
	install -Dm644 passmark-performancetest.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"

	sed -i -e 's|^Name=.*|Name=PassMark PerformanceTest|' \
		-e 's|^Exec=.*|Exec=/usr/bin/passmark-performancetest %u|' \
		usr/share/applications/com.passmark.performancetest.desktop
	install -Dm644 -t "$pkgdir/usr/share/applications" usr/share/applications/com.passmark.performancetest.desktop

	local _s
	for _s in 16 24 32 48 64 96 128 256; do
		install -Dm644 "$_app"/Icons_and_Artwork_v1/Windows/*/${_s}x${_s}_Icon.png \
			"$pkgdir/usr/share/icons/hicolor/${_s}x${_s}/apps/com.passmark.performancetest.png"
	done
}
