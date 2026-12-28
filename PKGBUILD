# Maintainer: alstruit <alsturit at gmail.com>
pkgname=projectorrays
_pkgnamePascal=ProjectorRays
pkgver=0.3.0
pkgrel=1
pkgdesc="A decompiler for Adobe (formerly Macromedia) Shockwave and Director."
arch=('x86_64')
url="https://github.com/ProjectorRays/ProjectorRays"
license=('MPL-2.0')
depends=('zlib' 'mpg123')
makedepends=('boost>=1.72.0' 'tinyxxd' 'cmake' 'ninja')
conflicts=('projectorrays-git')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ProjectorRays/ProjectorRays/archive/v${pkgver}.tar.gz")
sha256sums=('4b6ed09d5a35b33632e927e3b153f148baca6ffaf510e5099b14780ff5469616')

build() {
	cd "$_pkgnamePascal-$pkgver"
	cmake -B build-release -G Ninja -DPROJECTORRAYS_RELEASE=ON
	cmake --build build-release
}

package() {
	cd "$_pkgnamePascal-$pkgver"
	install -Dm755 "build-release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}
