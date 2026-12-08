# Maintainer: Jesper Jensen <jesper@jnsn.dev>

_gitname=videoframevr
pkgname=$_gitname-git
pkgver=0.11.0.r0.gbf3a5b4
pkgrel=1
pkgdesc="Native VR video player for the Steam Frame and SteamVR: 8K 180° and 360° video at 120 Hz"
arch=('x86_64')
url="https://github.com/seaweeduk/VideoFrameVR"
license=('GPL-3.0-only')
depends=(
	'cairo'
	'curl'
	'ffmpeg'
	'gdk-pixbuf2'
	'glib2'
	'glfw'
	'hicolor-icon-theme'
	'libbluray'
	'librsvg'
	'libssh'
	'libudfread'
	'mesa'
	'mpv'
	'nlohmann-json'
	'openxr'
	'pango'
	'sqlite'
	'vulkan-icd-loader'
)
makedepends=(
	'cgltf'
	'cmake'
	'git'
	'glslang'
	'ninja'
	'pkgconf'
	'vulkan-headers'
)
optdepends=(
	'noto-fonts-extra: additional fonts used by the menus'
	'zenity: dialogs used by some host-side scripts'
)
source=(
	"$_gitname::git+$url.git"
	"libsmb2.tar.gz::https://codeload.github.com/sahlberg/libsmb2/tar.gz/2bcb014b23a8c8cccf534eea8bda2fe5df453cfd"
)
sha256sums=('SKIP'
            '72727c2b6bb19367b4224e655cd41e1d80b453bf910e967cec5704cbbc40b589')

pkgver() {
	cd $_gitname
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	local smb2_source="$srcdir/libsmb2-2bcb014b23a8c8cccf534eea8bda2fe5df453cfd"
	local patch
	for patch in "$patchdir"/*.patch; do
		[[ -f $patch ]] || continue
		patch -d "$smb2_source" -p1 < "$patch"
	done
}

build() {
	# First we build and install the specific version of libsmb2 as a static
	# library into a private prefix
	local smb2_source="$srcdir/libsmb2-2bcb014b23a8c8cccf534eea8bda2fe5df453cfd"
	local smb2_prefix="$srcdir/smb2-prefix"
	cmake -B "$srcdir/libsmb2-build" -S "$smb2_source" -G Ninja \
		-D CMAKE_BUILD_TYPE=None \
		-D CMAKE_INSTALL_PREFIX="$smb2_prefix" \
		-D CMAKE_POLICY_VERSION_MINIMUM=3.5 \
		-D CMAKE_POSITION_INDEPENDENT_CODE=ON \
		-D BUILD_SHARED_LIBS=OFF \
		-D ENABLE_LIBKRB5=OFF -D ENABLE_GSSAPI=OFF -D ENABLE_EXAMPLES=OFF
	cmake --build "$srcdir/libsmb2-build"
	cmake --install "$srcdir/libsmb2-build"

	# Then we build against that prefix
	export PKG_CONFIG_LIBDIR="$smb2_prefix/lib/pkgconfig:/usr/lib/pkgconfig:/usr/share/pkgconfig"
	unset PKG_CONFIG_PATH

	local cmake_options=(
		-B build
		-S $_gitname
		-G Ninja
		-D CMAKE_BUILD_TYPE=None
		-D CMAKE_INSTALL_PREFIX=/usr
		-D CMAKE_INSTALL_LIBDIR=lib
	)

	cmake "${cmake_options[@]}"
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
