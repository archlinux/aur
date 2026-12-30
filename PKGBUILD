# Maintainer: Martin Rys <https://rys.rs/contact>

pkgname=wibo
pkgver=1.3.0
pkgrel=1
pkgdesc='Wrapper that can run simple command-line 32-bit Windows compiler binaries faster than Wine'
arch=('x86_64')
url='https://github.com/decompals/wibo/'
license=('MIT' 'LGPL-2.1-or-later')
depends=(
	'glibc'
	'libstdc++'
)
makedepends=('clang' 'cmake' 'lld' 'ninja' 'python')

# dev3 (2025-11-05) as per upstream cmake - seems odd though?
# https://github.com/decompals/wibo/issues/185
_mimalloc_commit=69c5c5c402bf0414ff4a366697ecbd5c7578dc02
# For updates see https://github.com/encounter/winedll/releases
_winedll_tag=2026-09-29
source=(
	"${pkgname}-${pkgver}.tar.gz::https://github.com/decompals/${pkgname}/archive/refs/tags/${pkgver}.tar.gz"
	"mimalloc-${_mimalloc_commit}.tar.gz::https://github.com/microsoft/mimalloc/archive/${_mimalloc_commit}.tar.gz"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/crtdll.dll"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/msvcrt.dll"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/msvcirt.dll"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/msvcrt20.dll"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/msvcrt40.dll"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/msvcr71.dll"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/msvcr90.dll"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/msvcr100.dll"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/msvcr120.dll"
	"https://github.com/encounter/winedll/releases/download/${_winedll_tag}/ucrtbase.dll"
)
sha256sums=(
	'ecd36b4b1fc6796b7ac1571f74361f32697e685a597a757abfade478a63bbdd3'
	'fd7e9e0dc1c067e1eb2eb9492f730be270ccf89a53d1ca0d63c573a3ab3d2cb9'
	'3caf465b10ae4cb2127bc535e91a39c644b605253130d523fbf122760f422c0b'
	'9dea2e3c73dc071430772aae0417534fd76c7be082939d9623be5432227605e3'
	'2086a637fb2aecb754510761f0dd04b79694e10526c4f8964e262c8cccca9db4'
	'f603f5e4c20e54f2475c940199064f2f81fac5f3ae5e1b7a73bd130691a1e78c'
	'd37ea23b4c36b2377817617d2a93fb53bd3bfde40a5c0ecec502b623439fe50e'
	'3f56fd7107c45626c9e6904e6bea7e832933ea4879a743195e7fa09ab085ddac'
	'9294a314266a6a7cd828f6d3d84b956283e1db13830b8fb27fd5429cbd966f29'
	'624d89f0cfb67d9153582910e81d3748971959a16d3872e4503afd7708912692'
	'f1dd6500a7aa4cf58c3c17f3d3b091f00138f7b465c363efef4bf20119a1bcaf'
	'1d5e5bbf3a766e031d7d208659c097c944985cbcbc2725d3f926f220d6e22c16'
)

build() {
	local _dll _cmake_args=()
	for _dll in crtdll msvcrt msvcirt msvcrt20 msvcrt40 msvcr71 msvcr90 msvcr100 msvcr120 ucrtbase; do
		_cmake_args+=("-D${_dll^^}_DLL=${srcdir}/${_dll}.dll")
	done

	cmake -S "${pkgname}-${pkgver}" -B build -G Ninja \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_C_COMPILER=clang \
		-DCMAKE_CXX_COMPILER=clang++ \
		-DCMAKE_LINKER_TYPE=LLD \
		-DWIBO_VERSION="${pkgver}" \
		-DWIBO_ENABLE_FIXTURE_TESTS=OFF \
		-DWIBO_ENABLE_LTO=OFF \
		-DFETCHCONTENT_SOURCE_DIR_MIMALLOC="${srcdir}/mimalloc-${_mimalloc_commit}" \
		"${_cmake_args[@]}"
	AUTOVENV=0 cmake --build build
}

package() {
	install -Dm755 build/wibo "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 "${pkgname}-${pkgver}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "mimalloc-${_mimalloc_commit}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/mimalloc.LICENSE"
}
