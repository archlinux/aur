# Maintainer: Mathieu Grenet <mathieu@mgth.fr>
#
# mpv-omniphony — mpv built with the ad_orender spatial audio decoder
# (liborender, from the `orender` package). Replaces the stock mpv.
# Non-spatial streams still play via ad_lavc as usual.
#
# Lives in packaging/ (not the repo root) so makepkg's $srcdir/$pkgdir don't
# collide with the repo's own src/ directory.
#
# Self-contained: fetches the tag of the mpv fork the release was built from
# (mpv plus the orender integration, nothing to patch) and this repo's release
# tarball (licence texts), so it builds from the AUR without a checkout of the
# mpv-omniphony repo.

pkgname=mpv-omniphony
_tag=v0.8.0              # mpv-omniphony release tag
_forktag=orender-v0.8.0  # mgth/mpv tag that release builds: MPV_FORK_STABLE_TAG of mpv-fork.env at $_tag
_mpvver=0.42.0           # upstream mpv release the fork tag is based on (without the 'v')
pkgver=0.8.0             # $_tag without the 'v' (hyphens, if any, become '.')
pkgrel=1
pkgdesc="mpv with the orender spatial audio decoder (object rendering via liborender)"
arch=('x86_64')
url="https://github.com/mgth/mpv-omniphony"
license=('GPL-3.0-or-later')
# ffmpeg, libass and libplacebo are declared twice on purpose: once as packages
# (so the right provider gets pulled in) and once as bare sonames. makepkg's
# find_libdepends() rewrites every bare `.so` entry into `name.so=MAJOR-64`
# read from the binaries actually built here (e.g. libavcodec.so=63-64), so a
# soname bump in ffmpeg/libass/libplacebo makes pacman refuse the upgrade until
# this package is rebuilt, instead of letting the installed mpv break.
# This is not hypothetical: 0.4.2-1 was built against ffmpeg 8 (libavcodec.so.62),
# ffmpeg 9 landed, pacman said nothing, and /usr/bin/mpv died at startup with
# "error while loading shared libraries: libavcodec.so.62".
# The two version floors are not ABI guards (a `>=` bound is satisfied by
# every later release, so it cannot catch a soname bump; only the soname deps
# give ABI safety). `libplacebo>=7.387.0` is what mpv 0.42.0 refuses to build
# without. `ffmpeg>=2:9.0` is a *feature* floor: mpv 0.42.0 builds against
# older ones, but plays a Dolby Vision profile 7 enhancement layer only when
# FFmpeg has the dovi_split BSF and the DoVi stream group, which 9.0 brought.
# With both, this package does what mpv-omniphony-fel was a separate package
# for. It links the distribution's libplacebo as it is: the patch of
# patches-libplacebo/ (FP16 for externally managed color) is not applied here.
# Only mpv's mandatory libraries are listed as sonames; feature-dependent ones
# (libbluray, libcdio, lcms2...) vary with what is present at build time and
# would just warn on builds that skip them.
depends=('orender>=0.8.0' 'ffmpeg>=2:9.0' 'libass' 'libplacebo>=7.387.0' 'luajit' 'libx11' 'mesa'
         'libavcodec.so' 'libavdevice.so' 'libavfilter.so' 'libavformat.so'
         'libavutil.so' 'libswresample.so' 'libswscale.so'
         'libass.so' 'libplacebo.so')
optdepends=('harletty-bridge: decode compressed/object-audio formats via the orender bridge plugin')
makedepends=('meson' 'ninja' 'python')
# Match the repo mpv's epoch (1:) so `mpv>=1:x` dependencies resolve, and
# advertise the bundled libmpv soname like the repo package does (python-mpv,
# celluloid & co depend on it).
# mpv-omniphony-fel was the separate package for the enhancement layer, up to
# 0.7.0: this one takes its place.
provides=("mpv=1:$_mpvver" 'libmpv.so=2-64' 'mpv-omniphony-fel')
conflicts=('mpv' 'mpv-omniphony-fel')
replaces=('mpv-omniphony-fel')
source=("mpv-$_forktag.tar.gz::https://github.com/mgth/mpv/archive/refs/tags/$_forktag.tar.gz"
        "mpv-omniphony-$_tag.tar.gz::https://github.com/mgth/mpv-omniphony/archive/refs/tags/$_tag.tar.gz")
# The fork tag's tarball, then this repository's. Both from `updpkgsums`.
sha256sums=('0fcf317403071df60c0016dfe89d1f10396d8d706de3a7c79f1c0b77d767c511'
            '264e9b514c85d30a1f7879994979b01cab34483904466991b91c0bd7fedc24d5')

_mpv="mpv-$_forktag"              # extracted fork tarball
_repo="mpv-omniphony-${_tag#v}"   # extracted repo tarball (COPYING, notices)

build() {
    cd "$srcdir/$_mpv"
    # --auto-features=auto: undo arch-meson's blanket `enabled`, which would
    # force platform-foreign features (e.g. win32-threads) and fail.
    arch-meson build --auto-features=auto -Dorender=enabled
    meson compile -C build
}

package() {
    cd "$srcdir/$_mpv"
    meson install -C build --destdir="$pkgdir"

    # License + third-party notices for the combined work (GPL-3.0-or-later,
    # see the repo's README "License" section).
    install -Dm644 "$srcdir/$_repo/COPYING" \
        "$pkgdir/usr/share/licenses/$pkgname/COPYING"
    install -Dm644 "$srcdir/$_repo/THIRD-PARTY-NOTICES.md" \
        "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
}
