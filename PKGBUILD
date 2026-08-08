# Maintainer: Nicolas Guillaumin <nicolas plus archlinux at guillaumin dot me>
# Maintainer: Michael Hauspie <mickeymtp@gmail.com>
# Maintainer: andreas_baumann
pkgname=hxc-floppy-emulator
pkgver=2.16.13.1
pkgrel=2
pkgdesc="HxC Floppy Emulator toolkit"
arch=('i686' 'x86_64')
url="http://hxc2001.com"
license=('GPL')
makedepends=('git')
depends=('fltk>=1.3')
_archive=HxCFloppyEmulator_V${pkgver//./_}
source=("https://github.com/jfdelnero/HxCFloppyEmulator/archive/refs/tags/$_archive.tar.gz"
        "fix-adfReleaseDevice-signature.patch")
md5sums=('a9b055a2df6028533bccd39a21794e19'
         '8a294c04735b1772c98d26ab7cbe90c4')

prepare() {
    cd "$srcdir/HxCFloppyEmulator-$_archive"

    # Fix build failure with newer GCC (incompatible pointer type for
    # adfReleaseDevice), fixed upstream after this release:
    # https://github.com/jfdelnero/HxCFloppyEmulator/issues/42
    patch -p1 -i "$srcdir/fix-adfReleaseDevice-signature.patch"

    # Patch makefile to use system fltk
    cd "$srcdir/HxCFloppyEmulator-$_archive/HxCFloppyEmulator_software/build/"
    sed -i /^FLTKLIB/d Makefile
    sed -i '/$(MAKE) fltk/d' Makefile
    sed -i 's@-I $(BASEDIR)/thirdpartylibs/fltk/fltk-1.x.x/@$(shell fltk-config --cxxflags)@g' Makefile
    sed -i 's@LDFLAGS += $(shell $(BASEDIR)/thirdpartylibs/fltk/fltk-1.x.x/fltk-config --ldflags)@LDFLAGS += $(shell fltk-config --ldflags)@g' Makefile
}

build() {
    make -C "$srcdir/HxCFloppyEmulator-$_archive/build/"
}

package() {
    mkdir -p "$pkgdir/usr/lib" "$pkgdir/usr/bin"
    cp "$srcdir/HxCFloppyEmulator-$_archive/build/libhxcfe.so" "$pkgdir/usr/lib"
    cp "$srcdir/HxCFloppyEmulator-$_archive/build/libusbhxcfe.so" "$pkgdir/usr/lib"
    cp "$srcdir/HxCFloppyEmulator-$_archive/build/hxcfe" "$pkgdir/usr/bin"
    cp "$srcdir/HxCFloppyEmulator-$_archive/build/hxcfloppyemulator" "$pkgdir/usr/bin"
}
