# Maintainer: Huayu ZHANG <zhanghuayu1233@gmail.com>

pkgname=bochs-gdb-stub
pkgver=3.1
pkgrel=2
pkgdesc="A portable x86 PC emulation software package with gdbstub"
arch=('x86_64' 'aarch64')
url="http://bochs.sourceforge.net/"
license=('LGPL')
depends=('libgcc' 'libstdc++' 'libxrandr' 'libxpm' 'gtk2')
replaces=("bochs-gdb")
conflicts=("bochs-gdb")
source=("http://downloads.sourceforge.net/sourceforge/bochs/bochs-$pkgver.tar.gz")
sha256sums=('14aaf78dbe1337987923fffc4e7a962ae56abcf9a87474ace39e593f9f84ee84')

prepare() {
    # upstream's 3.1 tarball extracts to a bare "bochs/" dir, not "bochs-$pkgver/"
    if [ ! -d "$srcdir/bochs-$pkgver" ] && [ -d "$srcdir/bochs" ]; then
        mv "$srcdir/bochs" "$srcdir/bochs-$pkgver"
    fi

    cd "$srcdir/bochs-$pkgver"
    # 4.X kernel is basically 3.20
    sed -i 's/2\.6\*|3\.\*)/2.6*|3.*|4.*)/' configure*
}

build() {
    cd "$srcdir/bochs-$pkgver"

    ./configure \
        --prefix=/usr \
        --without-wx \
        --with-x11 \
        --with-x \
        --with-term \
        --disable-docbook \
        --enable-cpu-level=6 \
        --enable-fpu \
        --enable-3dnow \
        --enable-long-phy-address \
        --enable-pcidev \
        --enable-usb \
        --enable-gdb-stub

    sed -i 's/^LIBS = /LIBS = -lpthread/g' Makefile

    make
}

package() {
    cd "$srcdir/bochs-$pkgver"
    make DESTDIR="$pkgdir" install
    chmod 644 .bochsrc
    #mv .bochsrc "$pkgdir/etc/bochsrc-sample.txt"

    #fix name for bochs-gdb
    cd "$pkgdir/usr/bin"
    mv bochs bochs-gdb
    #fix directory&file conflic with bochs
    if [ $(uname -m) = "x86_64" ] \
    ;then \
        rm $pkgdir/usr/bin/bximage \
        rm -rfv $pkgdir/usr/share \
        rm -rfv $pkgdir/usr/etc \
    ;fi
}

