# Maintainer: EXtremeExploit <pedro.montes.alcalde@gmail.com>
# Contributor: Severin Kaderli <severin@kaderli.dev>
# Contributor: aimileus < $(echo YWltaWxpdXNAcHJvdG9ubWFpbC5jb20K | base64 -d)

_pkgname="vita3k"
pkgname="$_pkgname-git"
pkgver=r4713.187b09ede
pkgrel=1
pkgdesc="Experimental PlayStation Vita emulator"
arch=('x86_64')
url="https://github.com/Vita3K/Vita3K"
license=('GPL2')
makedepends=(
	'boost'
	'clang'
	'cmake'
	'git'
	'libxi'
	'libxss'
	'libxtst'
	'lld'
	'ninja'
)
depends=(
	'python'
	'dbus'
	'libcurl-gnutls'
	'sdl3'
    'qt6-base'
    'qt6-multimedia'
    'qt6-tools'
    'qt6-svg'
)
optdepends=(
	'vulkan-validation-layers: Descriptive vulkan errors'
)
provides=('vita3k')
conflicts=('vita3k')
source=(
	"$_pkgname"::"git+$url.git"
	"org.vita3k.vita3k.desktop"
	"vita3k-qt-translations.zip"::"https://github.com/nishinji/vita3k_translations/releases/latest/download/vita3k-qt-translations.zip"

	# submodules for vita3k
	'7zip'::'git+https://github.com/ip7z/7zip.git'
	'SPIRV-Cross'::'git+https://github.com/KhronosGroup/SPIRV-Cross.git'
	'VulkanMemoryAllocator-Hpp'::'git+https://github.com/YaaZ/VulkanMemoryAllocator-Hpp.git'
	'capstone'::'git+https://github.com/aquynh/capstone.git'
	'concurrentqueue'::'git+https://github.com/cameron314/concurrentqueue.git'
	'cubeb'::'git+https://github.com/mozilla/cubeb.git'
	'dirent'::'git+https://github.com/tronkko/dirent.git'
	'fmt'::'git+https://github.com/fmtlib/fmt.git'
	'glslang'::'git+https://github.com/KhronosGroup/glslang.git'
	'googletest'::'git+https://github.com/google/googletest.git'
    'libadrenotools'::'git+https://github.com/bylaws/libadrenotools.git'
	'nativefiledialog-extended'::'git+https://github.com/btzy/nativefiledialog-extended.git'
	'pugixml'::'git+https://github.com/zeux/pugixml.git'
	'sdl'::'git+https://github.com/libsdl-org/SDL.git'
	'spdlog'::'git+https://github.com/gabime/spdlog.git'
	'stb'::'git+https://github.com/nothings/stb.git'
	'tracy'::'git+https://github.com/wolfpld/tracy.git'
	'vita-toolchain'::'git+https://github.com/vitasdk/vita-toolchain.git'
	'vita3k-LibAtrac9'::'git+https://github.com/Vita3K/LibAtrac9.git'
	'vita3k-boost'::'git+https://github.com/Vita3K/ext-boost.git'
	'vita3k-dlmalloc'::'git+https://github.com/Vita3K/dlmalloc.git'
	'vita3k-dynarmic'::'git+https://github.com/Vita3K/dynarmic.git'
	'vita3k-ffmpeg'::'git+https://github.com/Vita3K/ffmpeg-core.git'
	'vita3k-libfat16'::'git+https://github.com/Vita3K/libfat16.git'
	'vita3k-printf'::'git+https://github.com/Vita3K/printf.git'
	'vita3k-psvpfstools'::'git+https://github.com/Vita3K/psvpfstools.git'
	'vita3k-substitute'::'git+https://github.com/Vita3K/substitute.git'
	'vita3k-zlib'::'git+https://github.com/korewawatchful/zlib.git'
	'xxHash'::'git+https://github.com/Cyan4973/xxHash.git'
	'yaml-cpp'::'git+https://github.com/jbeder/yaml-cpp.git'

	# submodules for VulkanMemoryAllocator-Hpp
	'VulkanMemoryAllocator'::'git+https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator.git'
	'Vulkan-Headers'::'git+https://github.com/KhronosGroup/Vulkan-Headers.git'

	# submodules for capstone
	#'tree-sitter-cpp'::'git+https://github.com/tree-sitter/tree-sitter-cpp.git'

	# submodules for cubeb
	#'googletest'::'git+https://github.com/google/googletest.git'
	'sanitizers-cmake'::'git+https://github.com/arsenm/sanitizers-cmake.git'

	# submodules for vita-toolchain
	'psp2rela'::'git+https://github.com/Princess-of-Sleeping/psp2rela.git'

	# submodules for vita3k-psvpfstools
	'libb64'::'git+https://github.com/korewawatchful/libb64.git'
	'libzrif'::'git+https://github.com/KorewaWatchful/libzrif.git'
	'psvpfsparser'::'git+https://github.com/Vita3K/psvpfsparser.git'
)
sha256sums=(
	'SKIP'
	'889982c3350282912181d0408a5dc60b045d6bd677f275f7c5e9fe7ea84c9acb'
	'SKIP' # Translations

	'SKIP' # 7zip
	'SKIP' # SPIRV-Cross
	'SKIP' # VulkabnMemoryAllocator-Hpp
	'SKIP' # capstone
	'SKIP' # concurrentqueue
	'SKIP' # cubeb
	'SKIP' # dirent
	'SKIP' # fmt
	'SKIP' # glslang
	'SKIP' # googletest
	'SKIP' # libadrenotools
	'SKIP' # nativefiledialog-extended
	'SKIP' # pugixml
	'SKIP' # sdl
	'SKIP' # spdlog
	'SKIP' # stb
	'SKIP' # tracy
	'SKIP' # vita-toolchain
	'SKIP' # vita3k-LibAtrac9
	'SKIP' # vita3k-boost
	'SKIP' # vita3k-dlmalloc
	'SKIP' # vita3k-dynarmic
	'SKIP' # vita3k-ffmpeg
	'SKIP' # vita3k-libfat16
	'SKIP' # vita3k-printf
	'SKIP' # vita3k-psvpfstools
	'SKIP' # vita3k-substitute
    'SKIP' # vita3k-zlib
	'SKIP' # xxHash
	'SKIP' # yaml-cpp

	'SKIP' # VulkanMemoryAllocator
	'SKIP' # Vulkan-Headers

	#'SKIP' # tree-sitter-cpp

	#'SKIP' #googletest
	'SKIP' #sanitizers-cmake

	'SKIP' # psp2rela

	'SKIP' # libb64
	'SKIP' # libzrif
	'SKIP' # psvpfsparser
)

pkgver() {
	cd "$srcdir/$_pkgname"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=9 HEAD)"
}

prepare() {
	cd "$srcdir/$_pkgname"

	_submodule_init() (
		git submodule init "$1"
		git submodule set-url "$1" "$2"
		git -c protocol.file.allow=always submodule update "$1"
	)
	(
		# submodules for vita3k
		local -A _submodules=(
			['7zip']='external/7zip'
			['SPIRV-Cross']='external/SPIRV-Cross'
			['VulkanMemoryAllocator-Hpp']='external/VulkanMemoryAllocator-Hpp'
			['capstone']='external/capstone'
			['concurrentqueue']='external/concurrentqueue'
			['cubeb']='external/cubeb'
			['dirent']='external/dirent'
			['fmt']='external/fmt'
			['glslang']='external/glslang'
			['googletest']='external/googletest'
			['libadrenotools']='external/libadrenotools'
			['nativefiledialog-extended']='external/nativefiledialog-extended'
			['pugixml']='external/pugixml'
			['sdl']='external/sdl'
			['spdlog']='external/spdlog'
			['stb']='external/stb'
			['tracy']='external/tracy'
			['vita-toolchain']='external/vita-toolchain'
			['vita3k-LibAtrac9']='external/LibAtrac9'
			['vita3k-boost']='external/boost'
			['vita3k-dlmalloc']='external/dlmalloc'
			['vita3k-dynarmic']='external/dynarmic'
			['vita3k-ffmpeg']='external/ffmpeg'
			['vita3k-libfat16']='external/libfat16'
			['vita3k-printf']='external/printf'
			['vita3k-psvpfstools']='external/psvpfstools'
			['vita3k-substitute']='external/substitute'
			['xxHash']='external/xxHash'
			['yaml-cpp']='external/yaml-cpp'
		)
		for key in ${!_submodules[@]} ; do
			_submodule_init "${_submodules[${key}]}" "${srcdir}/${key}"
		done
	)
	(
		# submodules for VulkanMemoryAllocator-Hpp
		cd "external/VulkanMemoryAllocator-Hpp"
		local -A _submodules=(
			['VulkanMemoryAllocator']='VulkanMemoryAllocator'
			['Vulkan-Headers']='Vulkan-Headers'
		)
		for key in ${!_submodules[@]} ; do
			_submodule_init "${_submodules[${key}]}" "${srcdir}/${key}"
		done
	)
	(
		# submodules for cubeb
		cd "external/cubeb"
		local -A _submodules=(
			['googletest']='googletest'
			['sanitizers-cmake']='cmake/sanitizers-cmake'
		)
		for key in ${!_submodules[@]} ; do
			_submodule_init "${_submodules[${key}]}" "${srcdir}/${key}"
		done
	)
	(
		# submodules for vita-toolchain
		cd "external/vita-toolchain"
		local -A _submodules=(
			['psp2rela']='psp2rela'
		)
		for key in ${!_submodules[@]} ; do
			_submodule_init "${_submodules[${key}]}" "${srcdir}/${key}"
		done
	)
	(
		# submodules for vita3k-psvpfstools
		cd "external/psvpfstools"
		local -A _submodules=(
			['libb64']='libb64'
			['libzrif']='libzrif'
			['psvpfsparser']='psvpfsparser'
			['vita3k-zlib']='zlib'
		)
		for key in ${!_submodules[@]} ; do
			_submodule_init "${_submodules[${key}]}" "${srcdir}/${key}"
		done
	)
}

build() {
	cd "$srcdir/$_pkgname"

	export BUILDPRESET=linux-ninja-clang

	# Needed to have correct title version
	git remote set-url origin ${url}

    local cmake_options=(
        --preset ${BUILDPRESET}
        -B build
        # -S $pkgname-$pkgver
        -W no-author
        -D CMAKE_INSTALL_PREFIX=/usr
        -D XXH_X86DISPATCH_ALLOW_AVX=ON
    )

	# Configure
	cmake "${cmake_options[@]}"

	mkdir -p "build/qt_translations"
	if ! bsdtar -xf "$srcdir/vita3k-qt-translations.zip" -C "build/qt_translations"; then
        echo "Failed to unpack archive. Building without it."
    fi

	# Build
	cmake --build build --config Release
}

package() {
	depends+=(
		'hicolor-icon-theme'
		'xdg-desktop-portal'
	)

	cd "$srcdir/$_pkgname"

	install -Dm644 "build/bin/Release/COPYING.txt" "$pkgdir/usr/share/licenses/$_pkgname/COPYING.txt"
    install -Dm644 "build/bin/Release/org.vita3k.vita3k.metainfo.xml" "$pkgdir/usr/share/metadata/org.vita3k.vita3k.metainfo.xml"
    install -Dm644 "build/bin/Release/org.vita3k.vita3k.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/org.vita3k.vita3k.svg"
	install -Dm644 "build/bin/Release/README.md" "$pkgdir/usr/share/doc/$_pkgname/README.md"
    install -Dm755 "build/bin/Release/Vita3K" "$pkgdir/usr/bin/vita3k"
    rm -f "build/bin/Release/COPYING.txt"
    rm -f "build/bin/Release/org.vita3k.vita3k.metainfo.xml"
    rm -f "build/bin/Release/org.vita3k.vita3k.svg"
    rm -f "build/bin/Release/README.md"
    rm -f "build/bin/Release/Vita3K"

    # Once everything is taken care of, we can copy everything to /usr/share/
    mkdir -p "$pkgdir/usr/share/$_pkgname/"
    cp -r "build/bin/Release/"* "$pkgdir/usr/share/$_pkgname/"

	install -Dm644 "$srcdir/org.vita3k.vita3k.desktop" "$pkgdir/usr/share/applications/org.vita3k.vita3k.desktop"
}
