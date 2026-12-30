# Maintainer: SteamedFish <steamedfish@hotmail.com>
#
# OnAir speech codec plug-ins (onair-codec-<id>.so), built offline from OnAir's
# own wrapper (tools/codec-builder/onair_codec_wrapper.c) statically linked with
# mbelib-neo. Equivalent to running OnAir's tools/codec-builder/build-codecs.sh,
# except fully offline via pinned source tarballs (chroot build safe).
#
# mbelib-neo is pinned to the current release tag v2.6.16 instead of the older
# commit a3c7bbda (2.6.2) named in OnAir's helper script: that older commit's
# pinned pffft dependency (77a7ecda) no longer exists on GitHub after an upstream
# history rewrite, whereas v2.6.16's pinned pffft-neo commit below is published
# and hash-verified by mbelib-neo's own tools/ci-dependency-pins.env. The wrapper
# targets the mbelib-neo 2.x API and builds and passes decode smoke tests on 2.6.16.
#
# INSTALL PATH NOTE: unlike libonair_dra.so, speech codec plug-ins are loaded via
# app/codec/speech_codec_ui.cpp codecSearchPaths() -> systemCodecDirs(), which
# searches ONLY user codecs dir, the GUI extra dir, ONAIR_CODEC_DIR and
# <exeDir>/codecs (for /usr/bin/onair that is /usr/bin/codecs), NOT /usr/lib/onair
# or /usr/lib. Installing to /usr/bin/codecs makes BOTH the runtime loader and
# Settings > Advanced > Optional libraries and codecs find the files.
#
# Codec notices & patents: TETRA ACELP, AMBE, AMBE+2 and IMBE are patented vocoders
# (tetra codebooks also carry mbelib-neo's LicenseRef-ETSI-EN-300-395-2-data
# attribution notice, included under licenses). OnAir does not load a plug-in
# until you accept its one-time notice in the GUI. Encrypted calls are never
# decoded by OnAir. Check local patent and radio-listening rules first.

pkgbase=onair-codecs
pkgname=('onair-codec-tetra' 'onair-codec-ambe2' 'onair-codec-ambe' 'onair-codec-imbe' 'onair-codec-ysf')
pkgver=2.6.16
pkgrel=1
pkgdesc="OnAir speech codec plug-ins built from mbelib-neo"
arch=('x86_64' 'aarch64')
url="https://github.com/arancormonk/mbelib-neo"
license=('GPL-3.0-or-later' 'GPL-2.0-or-later' 'ISC' 'LicenseRef-PFFFT')
makedepends=('cmake' 'python')
options=('!lto' '!debug')

# pffft-neo revision pinned by mbelib-neo's tools/ci-dependency-pins.env
# (prepare() enforces that the two match). _onairver selects the OnAir tag
# that provides onair_codec_wrapper.c.
_pffft_sha=e8596da7ce2b28b325b3224bf95bcf88427aefbb
_onairver=5.8
source=("mbelib-neo-$pkgver.tar.gz::https://github.com/arancormonk/mbelib-neo/archive/refs/tags/v$pkgver.tar.gz"
        "pffft-neo-$_pffft_sha.tar.gz::https://codeload.github.com/arancormonk/pffft-neo/tar.gz/$_pffft_sha"
        "OnAir-$_onairver.tar.gz::https://github.com/adswill/OnAir/archive/refs/tags/v$_onairver.tar.gz")
sha256sums=('c0fce3e64ab69a33c4a185cf07f50272688df0acd5bab881202f0dccae6075b0'
            'db95437f1deb7022cc5c551a35743e94635c6bf9e1124c6ab710a7ba727a7c09'
            '6384a8af792e0b83f79d932fd9d8abb3989cfca31aa33ac664ba3fd53f41ecec')

prepare() {
    # 5.1 changed the GitHub archive top-level directory from OnAir-$ver to
    # OnAir-SDR-$ver; normalize it.
    if [[ -d "OnAir-SDR-$_onairver" && ! -e "OnAir-$_onairver" ]]; then
        mv "OnAir-SDR-$_onairver" "OnAir-$_onairver"
    fi
    # Refuse to build if an mbelib-neo bump changed its pffft pin; _pffft_sha
    # must be reviewed and updated together with a matching archive sha256.
    if ! grep -qx "PFFFT_SHA=$_pffft_sha" "mbelib-neo-$pkgver/tools/ci-dependency-pins.env"; then
        echo "mbelib-neo PFFFT pin changed; update _pffft_sha and its sha256 in PKGBUILD before building." >&2
        return 1
    fi
}

build() {
    local mbe_src="$srcdir/mbelib-neo-$pkgver"
    cmake -S "$mbe_src" -B "$srcdir/mbe-build" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
        -DMBELIB_ENABLE_NATIVE=OFF \
        -DMBELIB_ENABLE_FAST_MATH=OFF \
        -DMBELIB_ENABLE_LTO=OFF \
        -DFETCHCONTENT_SOURCE_DIR_MBELIB_PFFFT="$srcdir/pffft-neo-$_pffft_sha" \
        -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
        -DMBELIB_BUILD_TESTS=OFF \
        -DMBELIB_BUILD_EXAMPLES=OFF \
        -DMBELIB_WARNINGS_AS_ERRORS=OFF \
        -DBUILD_SHARED_LIBS=OFF
    cmake --build "$srcdir/mbe-build" --target mbe-static

    local lib ver geninc
    lib="$(find "$srcdir/mbe-build" -name 'libmbe-neo.a' | head -n 1)"
    [[ -n "$lib" ]] || lib="$(find "$srcdir/mbe-build" -name 'libmbe*static*.a' | head -n 1)"
    [[ -n "$lib" ]] || { echo "static mbelib-neo library not found" >&2; return 1; }
    ver="$(find "$srcdir/mbe-build" -name version.h -path '*mbelib-neo*' | head -n 1)"
    [[ -n "$ver" ]] || { echo "generated mbelib-neo version.h not found" >&2; return 1; }
    geninc="$(dirname "$(dirname "$ver")")"

    mkdir -p "$srcdir/plugins"
    local id upper
    for id in tetra ambe2 ambe imbe ysf; do
        upper="${id^^}"
        # -Wl,--exclude-libs,ALL keeps the static mbelib/pffft symbols private:
        # only the four onair_speech_* functions stay exported.
        # shellcheck disable=SC2086
        cc $CFLAGS $LDFLAGS -shared -fPIC -O2 -DMBE_STATIC=1 -DCODEC_"$upper" \
            -I"$mbe_src/include" -I"$geninc" -Wl,--exclude-libs,ALL \
            "$srcdir/OnAir-$_onairver/tools/codec-builder/onair_codec_wrapper.c" \
            "$lib" -lm -o "$srcdir/plugins/onair-codec-$id.so"
    done
}

check() {
    local id so
    for id in tetra ambe2 ambe imbe ysf; do
        so="$srcdir/plugins/onair-codec-$id.so"
        [[ "$(nm -D --defined-only "$so" | wc -l)" == 4 ]] || {
            echo "$so exports more than the four ABI functions:" >&2
            nm -D --defined-only "$so" >&2
            return 1
        }
        for sym in onair_speech_open onair_speech_close onair_speech_sample_rate onair_speech_decode; do
            nm -D --defined-only "$so" | grep -q " T ${sym}$" || { echo "$so missing $sym" >&2; return 1; }
        done
    done

    python3 - "$srcdir/plugins" <<'PY'
import ctypes, sys
from pathlib import Path
plugins = Path(sys.argv[1])
for cid, nbyte, nsamp in [('tetra', 137, 240), ('ambe2', 12, 160), ('ambe', 12, 160),
                          ('imbe', 23, 160), ('ysf', 7, 160)]:
    lib = ctypes.CDLL(str(plugins / f'onair-codec-{cid}.so'))
    lib.onair_speech_sample_rate.restype = ctypes.c_int
    lib.onair_speech_open.restype = ctypes.c_void_p
    lib.onair_speech_close.argtypes = [ctypes.c_void_p]
    lib.onair_speech_decode.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_size_t,
                                      ctypes.POINTER(ctypes.c_int16), ctypes.c_size_t]
    lib.onair_speech_decode.restype = ctypes.c_int
    assert lib.onair_speech_sample_rate() == 8000
    st = lib.onair_speech_open()
    assert st
    buf = (ctypes.c_int16 * 512)()
    n = lib.onair_speech_decode(st, b'\x00' * nbyte, nbyte, buf, 512)
    lib.onair_speech_close(st)
    assert n == nsamp, (cid, n, nsamp)
PY
}

_install_codec() {
    local id=$1
    install -Dm755 "$srcdir/plugins/onair-codec-$id.so" \
        "$pkgdir/usr/bin/codecs/onair-codec-$id.so"
    install -Dm644 "$srcdir/OnAir-$_onairver/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE-OnAir"
    install -Dm644 "$srcdir/mbelib-neo-$pkgver/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/mbelib-neo-$pkgver/LICENSES/"* \
        "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 "$srcdir/pffft-neo-$_pffft_sha/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE-pffft"
}

# Note: pkgdesc / depends / license assignments must sit directly inside each
# package_<name>() body on their own lines (makepkg's .SRCINFO generator greps
# the function text rather than evaluating helper functions).

package_onair-codec-tetra() {
    pkgdesc="OnAir speech codec plug-in: TETRA voice for clear calls (mbelib-neo)"
    depends=('glibc')
    license+=('LicenseRef-ETSI-EN-300-395-2-data')
    _install_codec tetra
}

package_onair-codec-ambe2() {
    pkgdesc="OnAir speech codec plug-in: AMBE+2 voice for DMR/NXDN/dPMR (mbelib-neo)"
    depends=('glibc')
    _install_codec ambe2
}

package_onair-codec-ambe() {
    pkgdesc="OnAir speech codec plug-in: AMBE voice for D-STAR (mbelib-neo)"
    depends=('glibc')
    _install_codec ambe
}

package_onair-codec-imbe() {
    pkgdesc="OnAir speech codec plug-in: IMBE voice for P25 phase 1 (mbelib-neo)"
    depends=('glibc')
    _install_codec imbe
}

package_onair-codec-ysf() {
    pkgdesc="OnAir speech codec plug-in: Yaesu Fusion V/D mode 2 voice (mbelib-neo)"
    depends=('glibc')
    _install_codec ysf
}
