# Maintainer: Kirill Zhumarin <kirill.zhumarin@gmail.com>
pkgname=elf2vkp-git
pkgver=1.1.7.r1.gc143ac9
pkgrel=1
pkgdesc='ELF and Intel HEX to V-Klay patch converter'
arch=(x86_64)
url='https://github.com/siemens-mobile-hacks/elf2vkp'
license=(MIT)
depends=(glibc libgcc libstdc++)
makedepends=(cmake git)
provides=("elf2vkp=$pkgver")
conflicts=(elf2vkp)
source=(
	"git+$url"
	git+https://github.com/p-ranav/argparse.git
)
sha256sums=('SKIP' 'SKIP')

pkgver() {
	cd elf2vkp
	git describe --long --tags --match 'v[0-9]*' --abbrev=7 | sed 's/^v//;s/-/.r/;s/-/./g'
}

prepare() {
	cd elf2vkp
	git config submodule.third_party/argparse.url "$srcdir/argparse"
	git -c protocol.file.allow=always submodule update --init third_party/argparse
}

build() {
	cmake -B build -S elf2vkp \
		-DCMAKE_BUILD_TYPE=RelWithDebInfo \
		-DCMAKE_INSTALL_PREFIX=/usr
	cmake --build build --parallel "$(nproc)"
}

check() {
	printf '%s\n' ':0400000001020304F2' ':00000001FF' > build/test.ihex
	build/elf2vkp -i build/test.ihex -b 0 --no-pragma -o build/test.vkp
	grep -Ex '0+: 01020304' build/test.vkp
}

package() {
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 elf2vkp/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 elf2vkp/third_party/argparse/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.argparse"
}
