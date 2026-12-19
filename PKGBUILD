# Maintainer: Alexandre Bouvier <contact@amb.tf>
_pkgname=super-haxagon
pkgname=$_pkgname-git
pkgver=3.9.1.r1.g88a8f6c
pkgrel=1
pkgdesc="A Super Hexagon clone"
arch=('aarch64' 'armv7h' 'i486' 'i686' 'pentium4' 'x86_64')
url="https://github.com/RedTopper/Super-Haxagon"
license=('GPL-3.0-or-later')
depends=('glibc' 'hicolor-icon-theme' 'sdl2' 'sdl2_mixer' 'sdl2_ttf')
makedepends=('cmake' 'git' 'libgcc' 'libstdc++')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
b2sums=('SKIP')

pkgver() {
	cd $_pkgname
	git describe --long --tags --abbrev=7 | sed 's/[^-]*-g/r&/;s/-/./g'
}

prepare() {
	cd $_pkgname
	sed -i 's|/app/||' driver/SDL2-Linux/resources/net.awalter.SuperHaxagon.desktop
	sed -i '/\.\/sdmc/c sdmc = std::unique_ptr<char, decltype(&SDL_free)>(SDL_GetPrefPath("RedTopper", "SuperHaxagon"), SDL_free).get();' driver/SDL2-Linux/source/PlatformLinuxSDL2.cpp
	sed -i "s|\./romfs|/usr/share/$_pkgname|" driver/SDL2-Linux/source/PlatformLinuxSDL2.cpp
}

build() {
	local options=(
		-B build
		-D CMAKE_BUILD_TYPE=Release
		-D CMAKE_CXX_FLAGS_RELEASE="-DNDEBUG"
		-D DRIVER_SDL2=ON
		-W no-author
	)
	cmake "${options[@]}" $_pkgname
	cmake --build build
}

package() {
	depends+=(
		'libgcc_s.so'
		'libstdc++.so'
	)

	cd $_pkgname
	# shellcheck disable=SC2154
	install -d "$pkgdir"/usr/share
	cp -dR --no-preserve=ownership romfs/. "$pkgdir"/usr/share/$_pkgname
	install -Dm755 -t "$pkgdir"/usr/bin ../build/SuperHaxagon
	install -Dm644 -t "$pkgdir"/usr/share/applications driver/SDL2-Linux/resources/net.awalter.SuperHaxagon.desktop
	install -Dm644 -t "$pkgdir"/usr/share/icons/hicolor/256x256/apps driver/SDL2-Linux/resources/net.awalter.SuperHaxagon.png
}
