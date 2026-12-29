# Maintainer: Engdyn <aur CAT engdyn DOG de>

_reponame=PaperBoat
_torch_tag=72960ca16f4723f96aaf4037b76072c230af8c11
_lus_tag=7f1bd60e9442d83acd3bee00c9d8a07270d0777e
_imgui_tag=v1.91.9b-docking
_stb_tag=0bc88af4de5fb022db643c2d8e549a0927749354
_threadpool_tag=v4.1.0
_prism_tag=862a22cf1a1d5cd9a3a0284d51876547cbfe076f
_monocypher_tag=0d85f98c9d9b0227e42cf795cb527dff372b40a4
_dr_libs_tag=da35f9d6c7374a95353fd1df1d394d44ab66cf01
_yaml_cpp_tag=yaml-cpp-0.9.0
_tinyxml2_tag=10.0.0
_zlib_tag=v1.3.1
_sdl_gamecontrollerdb_tag=ad9777100860e892d4970b7061e0efddd08f9f8a

pkgname=paperboat
pkgver=1.0.3
pkgrel=2
pkgdesc="An unofficial port of Paper Mario 64"
arch=("x86_64" "aarch64")
url="https://github.com/HarbourMasters/${_reponame}"
license=(CC0-1.0)
depends=(
	libgcc
	libstdc++
	libzip
	sdl2
	spdlog
	shaderc
	tinyxml2
	vulkan-icd-loader
	zenity
)
makedepends=(
	cmake
	gendesk
	git
	ninja
	nlohmann-json
	python
	vulkan-headers
)
optdepends=(
	"vulkan-driver: Vulkan backend (recommended)"
)
options=(!lto) # SEGV_MAPERR with LTO enabled
install=paperboat.install
source=(
	"git+https://github.com/HarbourMasters/${_reponame}.git#tag=${pkgver}"
	"git+https://github.com/HarbourMasters/Torch.git#tag=${_torch_tag}"
	"git+https://github.com/JeodC/libultraship.git#commit=${_lus_tag}"
	"imgui-${_imgui_tag}.tar.gz::https://github.com/ocornut/imgui/archive/${_imgui_tag}.tar.gz"
	"stb_image-${_stb_tag}.h::https://github.com/nothings/stb/raw/${_stb_tag}/stb_image.h"
	"thread-pool-${_threadpool_tag}.tar.gz::https://github.com/bshoshany/thread-pool/archive/${_threadpool_tag}.tar.gz"
	"prism-processor-${_prism_tag}.tar.gz::https://github.com/KiritoDv/prism-processor/archive/${_prism_tag}.tar.gz"
	"Monocypher-${_monocypher_tag}.tar.gz::https://github.com/LoupVaillant/Monocypher/archive/${_monocypher_tag}.tar.gz"
	"dr_libs-${_dr_libs_tag}.tar.gz::https://github.com/mackron/dr_libs/archive/${_dr_libs_tag}.tar.gz"
	"yaml-cpp-${_yaml_cpp_tag}.tar.gz::https://github.com/jbeder/yaml-cpp/archive/${_yaml_cpp_tag}.tar.gz"
	"tinyxml2-${_tinyxml2_tag}.tar.gz::https://github.com/leethomason/tinyxml2/archive/${_tinyxml2_tag}.tar.gz"
	"zlib-${_zlib_tag}.tar.gz::https://github.com/madler/zlib/archive/${_zlib_tag}.tar.gz"
	"gamecontrollerdb-${_sdl_gamecontrollerdb_tag}.txt::https://raw.githubusercontent.com/mdqinc/SDL_GameControllerDB/${_sdl_gamecontrollerdb_tag}/gamecontrollerdb.txt"
)
sha256sums=(
	'0f61fa46c71451a876ec8bc4ee44907ed3bb260e3d2d3023611a0d9cf9445790'
	'608903565e9520a45defd55ddea58be58ec517885b317380efa91f85a60d29f9'
	'91090651e65d9226ea0f9c12e31c55b99205ef16ebe295d5c7cec8564c4636d4'
	'466fdef9b18de15f0bb6e288e3d00ffa3d82200ec458ce5e4f724a161d9528a5'
	'c54b15a689e6a1f32c75e2ec23afa442e3e0e37e894b73c1974d08679b20dd5c'
	'be7abecbc420bb87919eeef729b13ff7c29d5ce547bdae284923296c695415bd'
	'af792a7e18713911d83090f7dcd06b02b1664d1b8a1f4bfd471c562c97a59a10'
	'7339f8a4729d5339ad6df61ba11937f8d5d163ba5a49edf5fdf3d8717b73d1a9'
	'2704d347f480ca1bc92233fb01747e4550cc8031735b6ea62ca9990ebb8851ae'
	'25cb043240f828a8c51beb830569634bc7ac603978e0f69d6b63558dadefd49a'
	'3bdf15128ba16686e69bce256cc468e76c7b94ff2c7f391cc5ec09e40bff3839'
	'17e88863f3600672ab49182f217281b6fc4d3c762bde361935e436a95214d05c'
	'c1f20cc2d80da42dcd056aaa95b4f1f1faa40eee7bb1bc8584b9633919b913b8'
)

prepare() {
	cd "${_reponame}"

	# Init git submodules
	git submodule init
	git config submodule.external/libultraship.url "${srcdir}/libultraship"
	git config submodule.external/torch.url "${srcdir}/Torch"
	git -c protocol.file.allow=always submodule update

	cd "${srcdir}"

	# Delete cmake instruction to download stb_image.h
	sed -i '/^file(DOWNLOAD .*)$/d' "${_reponame}/external/libultraship/cmake/dependencies/common.cmake"
	# Force copy stb_image.h to hardcoded path
	mkdir -p build/_deps/stb && cp -f stb_image-${_stb_tag}.h build/_deps/stb/stb_image.h

	# There's another DOWNLOAD instruction in PaperBoat's CMakeLists.txt which is downloading
	# sse2neon.h for aarch64 only. I'm not changing anything and let cmake do its things
	# since I'm not able to test the aarch64 build myself and it's not needed for x86_64.

	# Patch deps
	patch -p1 -d "imgui-${_imgui_tag:1}" -i "${srcdir}/libultraship/cmake/dependencies/patches/imgui-fixes-and-config.patch"

	# Generate .desktop
	gendesk -f -n \
		--pkgname "${pkgname}" \
		--name "PaperBoat" \
		--pkgdesc "${pkgdesc}" \
		--exec "${pkgname}" \
		--icon "${pkgname}" \
		--categories "Game" \
		--custom "Keywords=mario;nintendo"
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
		-D CMAKE_INSTALL_PREFIX=/opt/paperboat
		-D FETCHCONTENT_FULLY_DISCONNECTED=ON
		-D FETCHCONTENT_SOURCE_DIR_IMGUI="${srcdir}/imgui-${_imgui_tag:1}"
		-D FETCHCONTENT_SOURCE_DIR_THREADPOOL="${srcdir}/thread-pool-${_threadpool_tag:1}"
		-D FETCHCONTENT_SOURCE_DIR_PRISM="${srcdir}/prism-processor-${_prism_tag}"
		-D FETCHCONTENT_SOURCE_DIR_MONOCYPHER="${srcdir}/Monocypher-${_monocypher_tag}"
		-D FETCHCONTENT_SOURCE_DIR_DR_LIBS="${srcdir}/dr_libs-${_dr_libs_tag}"
		-D FETCHCONTENT_SOURCE_DIR_YAML-CPP="${srcdir}/yaml-cpp-${_yaml_cpp_tag}"
		-D FETCHCONTENT_SOURCE_DIR_TINYXML2="${srcdir}/tinyxml2-${_tinyxml2_tag}"
		-D FETCHCONTENT_SOURCE_DIR_ZLIB="${srcdir}/zlib-${_zlib_tag:1}"
		-D NON_PORTABLE=ON # Not implemented yet so it's not doing anything currently
	)

	cmake "${cmake_options[@]}"
	cmake --build build
}

package() {
	DESTDIR="${pkgdir}" cmake --install build

	install -Dm755 "${srcdir}/build/Paperboat" -t "${pkgdir}/opt/paperboat"
	install -Dm644 "${srcdir}/gamecontrollerdb-${_sdl_gamecontrollerdb_tag}.txt" "${pkgdir}/opt/paperboat/gamecontrollerdb.txt"
	install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${_reponame}/logo.png" "${pkgdir}/usr/share/pixmaps/paperboat.png"
	install -Dm644 "${_reponame}/LICENSE" -t "${pkgdir}/usr/share/licenses/paperboat"
	install -Dm644 "${_reponame}/README.md" -t "${pkgdir}/usr/share/doc/paperboat"

	cat <<'EOF' > "${srcdir}/paperboat"
#!/bin/sh
SHIP_HOME="$HOME/.local/share/paperboat" /opt/paperboat/Paperboat
EOF
	install -Dm755 "${srcdir}/paperboat" -t "${pkgdir}/usr/bin"
}
