# Maintainer: Jacko Dirks <jacko dot dirks at gmail dot com>

pkgname=ghdl-llvm-standalone
pkgver=6.1.0
pkgrel=2
arch=('x86_64')
pkgdesc='VHDL 2008/93/87 simulator - LLVM backend, libbacktrace support, no mcode dependencies'
url='https://github.com/ghdl/ghdl'
license=('GPL-2.0-or-later')

provides=(ghdl=$pkgver)
conflicts=(ghdl)

depends=(llvm-libs libstdc++ glibc bash libgcc)
makedepends=(gcc-ada clang git)
options=(!lto)

source=("$pkgname-$pkgver.tar.gz::https://github.com/ghdl/ghdl/archive/refs/tags/v$pkgver.tar.gz"
        "git+https://github.com/ianlancetaylor/libbacktrace.git#commit=0b9b49cf4a2c9229fc052d6716e1528b2f23e91a"
        )
sha256sums=('23af8b19f0e6e6a88229abd3714f4444ba89b18de46610833870dc0a6dcddce9'
            'SKIP'
            )

_build_libbacktrace() {
    pushd "libbacktrace"

    autoreconf -fi
    ./configure \
        --prefix="/usr" \
        --with-system-libunwind
    make

    popd
}

build() {
    _build_libbacktrace
    if [[ -v ADAFLAGS ]]; then
        export ADA_FLAGS=${ADAFLAGS}
    else
        export ADA_FLAGS="-O3 -pipe -march=native"
    fi

	cd "ghdl-$pkgver"
	./configure --prefix=/usr/ --with-llvm-config --disable-libghdl --with-backtrace-lib="$srcdir"/libbacktrace/.libs/libbacktrace.a

    NPROC=${NPROC:-1}
    make GNATMAKE="gnatmake -j${NPROC}"
}

package() {
	cd "ghdl-$pkgver"

	make DESTDIR="$pkgdir" install

	# Install man page
	install -Dm0644 -t "$pkgdir/usr/share/man/man1" doc/ghdl.1
	# Remove windows versions of the vendor scripts
	rm "$pkgdir"/usr/lib/ghdl/vendors/*.{ps1,psm1}
}
