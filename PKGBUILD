# Maintainer: SteamedFish <steamedfish@hotmail.com>
#
# FAAD2 with the HDC (HD Radio / NRSC-5) patch, built as libfaad_hdc.so for OnAir.
#
# OnAir's HD Radio sound loader (core/src/hdr/hdr_hdc.cpp) needs a FAAD2 build
# exporting NeAACDecInitHDC (added by nrsc5's faad2-hdc-support.patch); stock
# faad2 from [extra] lacks it and is refused by name. This package builds only
# the faad_hdc target (FAAD2 2.11.2 is the version the patch targets; newer
# releases break hunks) and installs ONLY the shared library into /usr/lib,
# so it never conflicts with the faad2 package (no headers, no pkgconfig,
# different soname). Both OnAir's runtime loader (codecFolders() includes
# /usr/lib, libfaad_hdc.so is an accepted name) and the Settings > Advanced
# status page (searchDirs() includes /usr/lib, pattern libfaad_hdc.so*) find it.
#
# HDC is a proprietary Xperi codec covered by patents. Whether you may build
# and use it depends on the patent rules where you live.

pkgname=faad2-hdc
pkgver=2.11.2
pkgrel=1
pkgdesc="FAAD2 with the HDC patch (libfaad_hdc.so) for HD Radio sound in OnAir"
arch=('x86_64' 'aarch64')
url="https://github.com/theori-io/nrsc5"
license=('GPL-2.0-or-later')
depends=('glibc')
makedepends=('cmake')
options=('!lto' '!debug')
# Patch comes from a pinned nrsc5 commit (its faad2-hdc-support.patch is meant
# for FAAD2 2.11.2); tarball URL avoids leaving an unignored *.patch in myrepo.
_nrsc5commit=5c0de4d593defb94d03896fa4798b8ab20bf448b
source=("faad2-$pkgver.tar.gz::https://github.com/knik0/faad2/archive/refs/tags/$pkgver.tar.gz"
        "nrsc5-$_nrsc5commit.tar.gz::https://github.com/theori-io/nrsc5/archive/$_nrsc5commit.tar.gz")
sha256sums=('3fcbd305e4abd34768c62050e18ca0986f7d9c5eca343fb98275418013065c0e'
            '4ab4c5c5baf34977a377eaa806cf02b9f50a65a5a28682406ca462f8a62b2d95')

prepare() {
    cd "faad2-$pkgver"
    # Fails loudly if a newer FAAD2 release no longer fits this patch; that is
    # the intended signal to review versions before shipping.
    patch -Np1 -i "$srcdir/nrsc5-$_nrsc5commit/support/faad2-hdc-support.patch"
}

build() {
    cmake -B build -S "faad2-$pkgver" \
        -DCMAKE_BUILD_TYPE=Release \
        -DBUILD_SHARED_LIBS=ON \
        -DFAAD_BUILD_CLI=OFF
    # Build only faad_hdc: stock libfaad/drm/fixed targets are neither needed
    # nor installed.
    cmake --build build --target faad_hdc
}

check() {
    for sym in NeAACDecInitHDC NeAACDecDecode NeAACDecClose \
               NeAACDecGetVersion NeAACDecGetErrorMessage; do
        nm -D --defined-only build/libfaad_hdc.so | grep -q " T ${sym}$" || {
            echo "libfaad_hdc.so missing symbol $sym" >&2
            return 1
        }
    done
}

package() {
    install -Dm755 build/libfaad_hdc.so "$pkgdir/usr/lib/libfaad_hdc.so"
    install -Dm644 "faad2-$pkgver/COPYING" "$pkgdir/usr/share/licenses/$pkgname/COPYING"
}
