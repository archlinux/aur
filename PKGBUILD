# Maintainer: SteamedFish <steamedfish@hotmail.com>
#
# AC-4 audio decoder library (libac4dec.so), built from Felbs/ac4-decoder
# (Apache-2.0, C99, links only libm). OnAir loads libac4dec.so at run time for
# Dolby AC-4 sound (ATSC 3.0 in the US/South Korea and some DVB services):
# ac4_dec.cpp searches native::codecFolders(), which includes /usr/lib
# (<bindir>/../lib), and optional_libs.cpp also lists /usr/lib/libac4dec.so*
# on its status page.
#
# Dolby AC-4 is a patented codec: this package only compiles the independent
# Apache-2.0 decoder from its author's source and ships no Dolby code. Whether
# you may use it depends on the patent rules where you live.

pkgname=libac4dec
pkgver=0.3.1
pkgrel=2
pkgdesc="AC-4 audio decoder in C99 (stereo, 5.1, immersive; used by OnAir via dlopen)"
arch=('x86_64' 'aarch64')
url="https://github.com/Felbs/ac4-decoder"
license=('Apache-2.0')
depends=('glibc')
options=('!lto' '!debug')
# The repository has no tags or releases; pin a commit (0.3.1 has the six
# run-time entry points OnAir requires). lilac tracks main and bumps pkgrel
# when a new commit lands (see lilac.yaml).
_commit=ca7733f4519f4fdf395cacdf2a793f0fbaaa61ff
source=("$pkgname-$_commit.tar.gz::https://github.com/Felbs/ac4-decoder/archive/$_commit.tar.gz")
sha256sums=('7847ada476c398bdfbad87c9132e8211be5202c505ecfefea03b4b8668f980e6')

build() {
    cd "ac4-decoder-$_commit/c"
    # Do NOT pass CFLAGS= as a make command-line argument: that overrides the
    # Makefile's own CFLAGS += (-fPIC, -Iinclude, -Isrc, -ffp-contract=off).
    # Environment CFLAGS from makepkg is picked up by CFLAGS ?= and appended to.
    # Makefile links with $(LDLIBS) only (not $(LDFLAGS)); fold LDFLAGS into LDLIBS
    # so Arch hardening flags (-z relro -z now -> FULL RELRO) reach the linker.
    make libac4dec.so LDLIBS="$LDFLAGS -lm"
}

check() {
    cd "ac4-decoder-$_commit/c"
    make libac4dec.so tests/unit_test tests/fuzz_test LDLIBS="$LDFLAGS -lm"
    ./tests/unit_test
    ./tests/fuzz_test tests/data/*.syn
    for sym in ac4dec_version ac4dec_open_options ac4dec_close \
               ac4dec_decode_interleaved ac4dec_flush_interleaved ac4dec_delay; do
        nm -D --defined-only libac4dec.so | grep -q " T ${sym}$" || {
            echo "libac4dec.so missing required symbol $sym" >&2
            return 1
        }
    done
}

package() {
    cd "ac4-decoder-$_commit"
    install -Dm755 c/libac4dec.so "$pkgdir/usr/lib/libac4dec.so"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
