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
	'webkit-fixes.c')
sha256sums=('51d1c6774228f81cf9d9dba0c0a90d7756f3059cd5567e1f185d92ee6b226001'
            'e575686fad679956f08cf6e17ba88357aa65efb558db65c1749b4d658c7df0cd'
            '530ad9a730d4a0903ad9e4e358f8c333a22aca851ac703764deb4a6c77adea0f'
            'c65ff211e70508d5b652c972ee3a471d8df57c0088deeb7ac510089c8f11038b')

prepare() {
	bsdtar -xf data.tar.gz
}

build() {
	gcc $CPPFLAGS $CFLAGS $LDFLAGS -shared -fPIC -o webkit-fixes.so webkit-fixes.c \
		$(pkg-config --cflags --libs webkitgtk-6.0)
}

package() {
	local _app="$pkgdir/opt/passmark-performancetest"

	# Read-only install; user data goes to the XDG dirs
	install -d "$_app"
	cp -r --no-preserve=ownership usr/local/share/PerformanceTest_V12/. "$_app/"
	install -Dm755 -t "$_app" webkit-fixes.so
	install -Dm644 -t "$_app" var/lib/PassMark/PerformanceTest12/userinfo12.dat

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
