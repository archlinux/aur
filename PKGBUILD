# Maintainer: Engdyn <aur CAT engdyn DOG de>

_reponame=Lighthouse
_torch_tag=7f5d55f9de53f96e61c11399cb3066f8dd8e835e
_lus_tag=e175b95944fd41003246edaaef27c9b46b5e6fb2
_sse2neon_tag=2272251cc3ad9cba8b8c47c4065811cfb396b802
_imgui_tag=v1.91.9b-docking
_stb_tag=0bc88af4de5fb022db643c2d8e549a0927749354
_threadpool_tag=v4.1.0
_prism_tag=1de054450e7b3c5f777d2e3dfcb228ad120c329d
_monocypher_tag=0d85f98c9d9b0227e42cf795cb527dff372b40a4
_dr_libs_tag=da35f9d6c7374a95353fd1df1d394d44ab66cf01
_yaml_cpp_tag=yaml-cpp-0.9.0
_tinyxml2_tag=10.0.0
_zlib_tag=v1.3.1
_sdl_gamecontrollerdb_tag=ad9777100860e892d4970b7061e0efddd08f9f8a

pkgname=lighthouse-banjokazooie
pkgver=1.2.2
pkgrel=1
pkgdesc="An unofficial port of Banjo-Kazooie"
arch=("x86_64" "aarch64")
url="https://github.com/HarbourMasters/${_reponame}"
license=(CC0-1.0)
depends=(
	libgcc
	libstdc++
	libvorbis
	libzip
	sdl2
	sdl2_net
	spdlog
	tinyxml2
	zenity
)
makedepends=(
	cmake
	gendesk
	git
	ninja
	nlohmann-json
	python
)
install=lighthouse.install
source=(
	"git+https://github.com/JiggyIndustries/${_reponame}.git#tag=${pkgver}"
	"Torch-${_torch_tag}::https://github.com/HarbourMasters/Torch/archive/${_torch_tag}.zip"
	"libultraship-${_lus_tag}.zip::https://github.com/JeodC/libultraship/archive/${_lus_tag}.zip"
	"sse2neon-${_sse2neon_tag}.h::https://raw.githubusercontent.com/DLTcollab/sse2neon/${_sse2neon_tag}/sse2neon.h"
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
	'75e91dede8b9bea76784ef5a4c5340949a800b773bab7b1b415a2b20f8335e35'
	'8dbd6f4db1d4157159fcbf4370489635555cfc016a1cf44a57263c052471b967'
	'7cae5d4eb624409fa4c8ac1d2fe7f10478e59397d8a83f8758e9a0b1ddb89d9f'
	'932e41317cc325846256695d2aa83812ff6b6d065c8994b73a461efaf1f10bc3'
	'466fdef9b18de15f0bb6e288e3d00ffa3d82200ec458ce5e4f724a161d9528a5'
	'c54b15a689e6a1f32c75e2ec23afa442e3e0e37e894b73c1974d08679b20dd5c'
	'be7abecbc420bb87919eeef729b13ff7c29d5ce547bdae284923296c695415bd'
	'c6cd9a44d62e3d6c94f4c1f91dc094c72f132a247e2eff687c5ae618bc9ae31d'
	'7339f8a4729d5339ad6df61ba11937f8d5d163ba5a49edf5fdf3d8717b73d1a9'
	'2704d347f480ca1bc92233fb01747e4550cc8031735b6ea62ca9990ebb8851ae'
	'25cb043240f828a8c51beb830569634bc7ac603978e0f69d6b63558dadefd49a'
	'3bdf15128ba16686e69bce256cc468e76c7b94ff2c7f391cc5ec09e40bff3839'
	'17e88863f3600672ab49182f217281b6fc4d3c762bde361935e436a95214d05c'
	'c1f20cc2d80da42dcd056aaa95b4f1f1faa40eee7bb1bc8584b9633919b913b8'
)
prepare() {
	cd "${_reponame}"

	# Copy Submodules
	rm -rf libultraship/*
	cp -r ../libultraship-${_lus_tag}/. libultraship/.
	rm -rf Torch/*
	cp -r ../Torch-${_torch_tag}/. Torch/.

	cd "${srcdir}"

	# Delete cmake instruction to download sse2neon and gamecontrollerdb
	sed -i '/^file(DOWNLOAD .*)$/d' "${_reponame}/CMakeLists.txt"

	# Force copy files to hardcoded paths
	mkdir -p build/_deps/{stb,sse2neon}
	cp -f stb_image-${_stb_tag}.h build/_deps/stb/stb_image.h
	cp -f sse2neon-${_sse2neon_tag}.h build/_deps/sse2neon/sse2neon.h
	cp -f gamecontrollerdb-${_sdl_gamecontrollerdb_tag}.txt build/gamecontrollerdb.txt

	# Patch deps
	patch -p1 -d "imgui-${_imgui_tag:1}" -i "${srcdir}/libultraship-${_lus_tag}/cmake/dependencies/patches/imgui-fixes-and-config.patch"

	# Generate .desktop
	gendesk -f -n \
		--pkgname "${pkgname}" \
		--name "Lighthouse" \
		--pkgdesc "${pkgdesc}" \
		--exec "${pkgname}" \
		--icon "${pkgname}" \
		--categories "Game" \
		--custom "Keywords=banjo-kazooie;nintendo"
}

build() {
	BAD_FLAG="-Werror=format-security"
	CXXFLAGS="${CXXFLAGS//$BAD_FLAG/}"

	local cmake_options=(
		-B build
		-S ${_reponame}
		-G Ninja
		-W no-author
		-D CMAKE_BUILD_TYPE=None
		-D CMAKE_C_FLAGS_NONE="-DNDEBUG"
		-D CMAKE_CXX_FLAGS_NONE="-DNDEBUG"
		-D CMAKE_INSTALL_PREFIX="/opt/${pkgname}"
		-D FETCHCONTENT_FULLY_DISCONNECTED=ON
		-D FETCHCONTENT_SOURCE_DIR_IMGUI="${srcdir}/imgui-${_imgui_tag:1}"
		-D FETCHCONTENT_SOURCE_DIR_THREADPOOL="${srcdir}/thread-pool-${_threadpool_tag:1}"
		-D FETCHCONTENT_SOURCE_DIR_PRISM="${srcdir}/prism-processor-${_prism_tag}"
		-D FETCHCONTENT_SOURCE_DIR_MONOCYPHER="${srcdir}/Monocypher-${_monocypher_tag}"
		-D FETCHCONTENT_SOURCE_DIR_DR_LIBS="${srcdir}/dr_libs-${_dr_libs_tag}"
		-D FETCHCONTENT_SOURCE_DIR_YAML-CPP="${srcdir}/yaml-cpp-${_yaml_cpp_tag}"
		-D FETCHCONTENT_SOURCE_DIR_TINYXML2="${srcdir}/tinyxml2-${_tinyxml2_tag}"
		-D FETCHCONTENT_SOURCE_DIR_ZLIB="${srcdir}/zlib-${_zlib_tag:1}"
		-D NON_PORTABLE=ON
	)

	cmake "${cmake_options[@]}"
	cmake --build build --target GeneratePortO2R
	cmake --build build
}

package() {
	DESTDIR="${pkgdir}" cmake --install build

	install -Dm755 "${srcdir}/build/Lighthouse" -t "${pkgdir}/opt/${pkgname}"
	install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${_reponame}/res/logo.png" "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
	install -Dm644 "${_reponame}/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
	install -Dm644 "${_reponame}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"

	cat <<'EOF' > "${srcdir}/${pkgname}"
#!/bin/sh
SHIP_HOME="$HOME/.local/share/lighthouse" /opt/lighthouse-banjokazooie/Lighthouse
EOF
	install -Dm755 "${srcdir}/${pkgname}" -t "${pkgdir}/usr/bin"
}
