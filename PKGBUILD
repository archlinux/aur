# Maintainer: dequis <dx@dxzone.com.ar>
# Maintainer: pspacek <pspacek@isc.org>
# Previous maintainer: Joel Teichroeb <joel@teichroeb.net>

pkgname=rr-git
pkgver=5.10.0.r147.g4d578ef4
pkgrel=1
pkgdesc='Record and Replay framework: lightweight recording and deterministic debugging'
arch=(i686 x86_64 aarch64)
url='https://rr-project.org/'
license=('MIT' 'BSD-2-Clause' 'FSFAP' 'CC0-1.0' 'snprintf')
depends=('gdb' 'capnproto' 'glibc' 'libgcc' 'libstdc++' 'zlib' 'zstd')
optdepends=(
  'python: for rr-collect-symbols.py'
  'bash: for signal-rr-recording.sh'
)
makedepends=('git' 'cmake' 'ninja' 'python-pexpect')
source=("git+https://github.com/rr-debugger/rr.git")
sha256sums=('SKIP')
provides=("rr=${pkgver}")
conflicts=('rr')
options=(!strip)

pkgver() {
	cd rr
	git describe --long --tags | sed -r 's/([^-]*-g)/r\1/;s/-/./g'
}

prepare() {
	cd rr
	mkdir -p build
}

build() {
	cd rr/build
	cmake \
		-GNinja \
		-Ddisable32bit=true \
		-DCMAKE_BUILD_TYPE=plain \
		-DCMAKE_INSTALL_PREFIX:PATH=/usr \
		-DBUILD_TESTS=OFF \
		-DWILL_RUN_TESTS=OFF \
		-DCMAKE_INSTALL_LIBDIR=lib \
		-DCMAKE_CXX_STANDARD=17 \
		..

	cmake --build .	 -- -v
}

package() {
	cd rr/build
	DESTDIR="${pkgdir}" cmake --build . -- -v install
	if check_option 'debug' n; then
		find "${pkgdir}/usr/bin" -type f -executable -exec strip $STRIP_BINARIES {} + || :
	fi
	cd ..
	install -D LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	# notices of bundled code with uncommon licenses are not part of LICENSE
	awk 'NR==1,/\*\//' third-party/proc-service/proc_service.h > "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.proc-service"
	awk '{print} /\*\//{if (++n == 2) exit}' third-party/snprintf/snprintf.c > "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.snprintf"
}
