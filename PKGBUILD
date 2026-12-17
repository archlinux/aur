# Maintainer: Greg Aluise <galuise@giantg.net>
# Contributor: Yamada Hayao <hayao@fascode.net>
# Contributor: David Mazieres (http://www.scs.stanford.edu/~dm/addr/)
# Contributor: Aviana Cruz <gwencroft@proton.me>

pkgname="droidcam-obs-plugin"
pkgver="2.5.1"
pkgrel="1"
pkgdesc="DroidCam camera source plugin for OBS Studio"
arch=("x86_64" "i686")
url="https://dev47apps.com/obs/"
_commit="ddfa8880451f088e19b0358635922cf000bcda6d"
_srcurl="https://github.com/dev47apps/droidcam-obs-plugin.git"
_pkgstem=${pkgname%-git}

license=('GPL-2.0-or-later')

depends=(
	'obs-studio'
	'ffmpeg'
	'libusbmuxd'
	'libjpeg-turbo'
	'libimobiledevice'
	'glibc'
	'libgcc'
	'libstdc++'
)

makedepends=(
	'git'
	'simde'
)

conflicts=("${pkgname}-git")

source=("${_pkgstem}::git+${_srcurl}#commit=${_commit}")
sha256sums=('SKIP')

prepare() {
	cd "$srcdir/$_pkgstem"

	mkdir -p build

	# Honor distribution linker flags.
	sed -i \
		's/$(CXX) $(CXXFLAGS) $(INCLUDES)/$(CXX) $(CXXFLAGS) $(LDFLAGS) $(INCLUDES)/' \
		Makefile

	# Correct library ordering for --as-needed.
	sed -i \
		's/$(LDD_LIBS) $(LDD_FLAG) $\^ $(STATIC)/$(LDD_FLAG) $^ $(STATIC) $(LDD_LIBS) -lavcodec -lavutil/' \
		Makefile
}

build() {
	cd "$srcdir/$_pkgstem"

	make \
		LIBUSBMUXD=libusbmuxd-2.0 \
		LIBIMOBILEDEV=libimobiledevice-1.0 \
		ALLOW_STATIC=no \
		LDFLAGS="$LDFLAGS -Wl,-z,defs"
}

package() {
	cd "$srcdir/$_pkgstem"

	install -Dm755 build/droidcam-obs.so \
		"$pkgdir/usr/lib/obs-plugins/droidcam-obs.so"

	local datadir="$pkgdir/usr/share/obs/obs-plugins/droidcam-obs"

	install -d "$datadir"
	cp -r data/locale "$datadir/"
}
