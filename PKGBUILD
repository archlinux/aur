# Maintainer: Engdyn <aur CAT engdyn DOG de>
# Contributor AltoXorg <atrl101 AT yahoo DOT com>

_reponame=2ship2harkinian
_lus_tag=7f9b86a593c526fc42261d7fe197100cecf57178
_OTRExporter_tag=32e088e28c8cdd055d4bb8f3f219d33ad37963f3
_ZAPDTR_tag=ee3397a365c5f350a60538c88f0643f155944836
_imgui_tag=v1.91.9b-docking
_stromlib_tag=v9.25
_stb_tag=0bc88af4de5fb022db643c2d8e549a0927749354
_libgfxd_tag=008f73dca8ebc9151b205959b17773a19c5bd0da
_threadpool_tag=v4.1.0
_prism_tag=1de054450e7b3c5f777d2e3dfcb228ad120c329d
_monocypher_tag=0d85f98c9d9b0227e42cf795cb527dff372b40a4
_dr_libs_tag=da35f9d6c7374a95353fd1df1d394d44ab66cf01

pkgname=2s2h
pkgver=5.0.1
pkgrel=2
pkgdesc="An unofficial port of The Legend of Zelda: Majora's Mask"
arch=("x86_64" "aarch64")
url="https://github.com/HarbourMasters/${_reponame}"
license=(CC0-1.0)
depends=(
	libgcc
	libogg
	libpng
	libstdc++
	libvorbis
	libzip
	opusfile
	sdl2
	spdlog
	tinyxml2
	zenity
)
makedepends=(
	cmake
	gendesk
	git
	lsb-release
	ninja
	nlohmann-json
	python
)
install=2s2h.install
source=(
	"git+https://github.com/HarbourMasters/${_reponame}.git#tag=${pkgver}"
	"git+https://github.com/Kenix3/libultraship.git#commit=${_lus_tag}"
	"git+https://github.com/HarbourMasters/OTRExporter.git#commit=${_OTRExporter_tag}"
	"git+https://github.com/HarbourMasters/ZAPDTR.git#commit=${_ZAPDTR_tag}"
	"imgui-${_imgui_tag}.tar.gz::https://github.com/ocornut/imgui/archive/${_imgui_tag}.tar.gz"
	"StormLib-${_stromlib_tag}.tar.gz::https://github.com/ladislav-zezula/StormLib/archive/${_stromlib_tag}.tar.gz"
	"stb_image-${_stb_tag}.h::https://github.com/nothings/stb/raw/${_stb_tag}/stb_image.h"
	"libgfxd-${_libgfxd_tag}.tar.gz::https://github.com/glankk/libgfxd/archive/${_libgfxd_tag}.tar.gz"
	"thread-pool-${_threadpool_tag}.tar.gz::https://github.com/bshoshany/thread-pool/archive/${_threadpool_tag}.tar.gz"
	"prism-processor-${_prism_tag}.tar.gz::https://github.com/KiritoDv/prism-processor/archive/${_prism_tag}.tar.gz"
	"Monocypher-${_monocypher_tag}.tar.gz::https://github.com/LoupVaillant/Monocypher/archive/${_monocypher_tag}.tar.gz"
	"dr_libs-${_dr_libs_tag}.tar.gz::https://github.com/mackron/dr_libs/archive/${_dr_libs_tag}.tar.gz"
)
sha256sums=(
	41bdfcbd317a4974395ed0cc64496e8616689fdb702201ec6d2db141e0c6593b
	24323b1eee183c8276141fc488bfa46698a5a2c5b10abc26567d5cc9eb10f331
	e786127cc2decab88ee65b4e273a9fecc339995d01ce9d74001b334dd24df09e
	75e2e08a069751af461acbf6ac932234a5bc4a5584f1ba1fedd3d396c5550536
	466fdef9b18de15f0bb6e288e3d00ffa3d82200ec458ce5e4f724a161d9528a5
	414ebf1bdd220f3c8bc9eb93c063bb30238b45b2cd6e403d6415e5b71d0c3a40
	c54b15a689e6a1f32c75e2ec23afa442e3e0e37e894b73c1974d08679b20dd5c
	fe96003644b1323ad596c60113fed4f354d15ad7f43ff4eaaeb5ef3155db90e1
	be7abecbc420bb87919eeef729b13ff7c29d5ce547bdae284923296c695415bd
	c6cd9a44d62e3d6c94f4c1f91dc094c72f132a247e2eff687c5ae618bc9ae31d
	7339f8a4729d5339ad6df61ba11937f8d5d163ba5a49edf5fdf3d8717b73d1a9
	2704d347f480ca1bc92233fb01747e4550cc8031735b6ea62ca9990ebb8851ae
)
prepare() {
	cd "${_reponame}"

	# Init git submodules
	git submodule init
	git config submodule.libultraship.url "${srcdir}/libultraship"
	git config submodule.OTRExporter.url "${srcdir}/OTRExporter"
	git config submodule.ZAPDTR.url "${srcdir}/ZAPDTR"
	git -c protocol.file.allow=always submodule update

	cd "${srcdir}"

	# Delete cmake instruction to download stb_image.h
	sed -i '/^file(DOWNLOAD .*)$/d' "${_reponame}/libultraship/cmake/dependencies/common.cmake"
	# Force copy stb_image.h to hardcoded path
	mkdir -p build/_deps/stb && cp -f stb_image-${_stb_tag}.h build/_deps/stb/stb_image.h

	# Patch deps
	patch -p1 -d "imgui-${_imgui_tag:1}" -i "${srcdir}/libultraship/cmake/dependencies/patches/imgui-fixes-and-config.patch"
	patch -p1 -d "StormLib-${_stromlib_tag:1}" -i "${srcdir}/libultraship/cmake/dependencies/patches/stormlib-optimizations.patch"

	# Generate .desktop
	gendesk -f -n \
		--pkgname "${pkgname}" \
		--name "2 Ship 2 Harkinian" \
		--pkgdesc "${pkgdesc}" \
		--exec "${pkgname}" \
		--icon "${pkgname}" \
		--categories "Game" \
		--custom "Keywords=2s2h;2ship;zelda;majora"
}

build() {
	local cmake_options=(
		-B build
		-S ${_reponame}
		-G Ninja
		-W no-author
		-D CMAKE_BUILD_TYPE=None
		-D CMAKE_C_FLAGS_NONE="-DNDEBUG"
		-D CMAKE_CXX_FLAGS_NONE="-DNDEBUG"
		-D CMAKE_INSTALL_PREFIX=/opt/2s2h
		-D FETCHCONTENT_FULLY_DISCONNECTED=ON
		-D FETCHCONTENT_SOURCE_DIR_IMGUI="${srcdir}/imgui-${_imgui_tag:1}"
		-D FETCHCONTENT_SOURCE_DIR_STORMLIB="${srcdir}/StormLib-${_stromlib_tag:1}"
		-D FETCHCONTENT_SOURCE_DIR_LIBGFXD="${srcdir}/libgfxd-${_libgfxd_tag}"
		-D FETCHCONTENT_SOURCE_DIR_THREADPOOL="${srcdir}/thread-pool-${_threadpool_tag:1}"
		-D FETCHCONTENT_SOURCE_DIR_PRISM="${srcdir}/prism-processor-${_prism_tag}"
		-D FETCHCONTENT_SOURCE_DIR_MONOCYPHER="${srcdir}/Monocypher-${_monocypher_tag}"
		-D FETCHCONTENT_SOURCE_DIR_DR_LIBS="${srcdir}/dr_libs-${_dr_libs_tag}"
		-D NON_PORTABLE=ON
	)

	cmake "${cmake_options[@]}"
	cmake --build build --target Generate2ShipOtr
	cmake --build build
}

package() {
	DESTDIR="${pkgdir}" cmake --install build --component ship
	DESTDIR="${pkgdir}" cmake --install build --component 2s2h
	DESTDIR="${pkgdir}" cmake --install build --component extractor

	install -dm755 "${pkgdir}/usr/bin"
	ln -s "/opt/2s2h/2s2h.elf" "${pkgdir}/usr/bin/2s2h"
	install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${_reponame}/mm/linux/2s2hIcon.png" "${pkgdir}/usr/share/pixmaps/2s2h.png"
	install -Dm644 "${_reponame}/LICENSE" -t "${pkgdir}/usr/share/licenses/2s2h"
	install -Dm644 "${_reponame}/README.md" -t "${pkgdir}/usr/share/doc/2s2h"
}
