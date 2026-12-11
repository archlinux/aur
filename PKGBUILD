# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: éclairevoyant
# Contributor: David Husička <contact at bydave dot net>

pkgbase=libdxvk
pkgname=('libdxvk' 'lib32-libdxvk')
pkgver=3.2.1
pkgrel=1
pkgdesc="Vulkan-based implementation of D3D8, 9, 10 and 11 for Linux"
arch=(x86_64)
url="https://github.com/doitsujin/dxvk"
license=(Zlib)
_depends=(glibc sdl2 sdl3 glfw vulkan-icd-loader libdisplay-info)
_32depends=(lib32-glibc lib32-sdl2 lib32-sdl3 lib32-vulkan-icd-loader lib32-libdisplay-info)
makedepends=(git glslang meson ${_depends[@]} ${_32depends[@]})
source=("$pkgname::git+$url.git#tag=v${pkgver}"
	"git+https://github.com/Joshua-Ashton/mingw-directx-headers.git"
	"git+https://github.com/KhronosGroup/Vulkan-Headers.git"
	"git+https://github.com/KhronosGroup/SPIRV-Headers.git"
	"git+https://github.com/doitsujin/libdisplay-info.git"
	"git+https://github.com/doitsujin/dxbc-spirv.git")
sha256sums=('08a9c23e1fab157daefcbebecee66707b85e732445590be50a7040f0c32b7f40'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

prepare() {
	cd "$srcdir/$pkgname"
	git submodule init
	git config submodule.include/native/directx.url "$srcdir/mingw-directx-headers"
	git config submodule.include/vulkan.url "$srcdir/Vulkan-Headers"
	git config submodule.include/spirv.url "$srcdir/SPIRV-Headers"
	git config submodule.subprojects/libdisplay-info.url "$srcdir/libdisplay-info"
	git config submodule.subprojects/dxbc-spirv.url "$srcdir/dxbc-spirv"
	git -c protocol.file.allow=always submodule update
	cd "$srcdir/$pkgname/subprojects/dxbc-spirv"
	git submodule init
	git config submodule.submodules/spirv_headers.url "$srcdir/SPIRV-Headers"
	git -c protocol.file.allow=always submodule update
}

build() {
	cd "$srcdir"
	arch-meson -Dbuild_id=true \
	"$pkgname" build

	meson compile -C build

	CFLAGS+=" -m32" CXXFLAGS+=" -m32" \
	LDFLAGS+=" -m32" arch-meson -Dbuild_id=true \
	--pkg-config-path='/usr/lib32/pkgconfig' \
	-Dnative_glfw=disabled \
	--libdir=lib32 \
	"$pkgname" build32

	meson compile -C build32
}

package_libdxvk() {
	depends=(${_depends[@]})
	provides=(libdxvk_dxgi.so libdxvk_d3d8.so libdxvk_d3d9.so libdxvk_d3d10core.so
		libdxvk_d3d11.so)
	cd "$srcdir"

	meson install -C build --destdir "$pkgdir"
	install -Dm644 $pkgname/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
	rm -rf "${pkgdir}/usr/include/libdisplay-info" "${pkgdir}/usr/lib/pkgconfig"
}

package_lib32-libdxvk() {
	pkgdesc+=" (32-bit)"
	depends=(${_32depends[@]})
	optdepends=('libdxvk: DXVK headers')
	cd "$srcdir"

	install -Dm644 "${pkgname:6}"/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
	meson install -C build32 --destdir "$pkgdir"
	rm -rf "${pkgdir}/usr/include" "${pkgdir}/usr/lib32/pkgconfig"
}
