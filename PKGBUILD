# Maintainer: fnrir <fnr1r@protonmail.com>
_pkgbase=nekojishi
pkgname="${_pkgbase}-bin"
pkgver=1.06
pkgrel=1
pkgdesc='A free furry/kemono visual novel'
arch=(x86_64 i686)
url="https://nekojishi.games/en-index.html"
license=("LicenseRef-freeware")
depends=(
    sh glibc
    # libsteam_api.so
    libstdc++
    # libGLEW.so.1.7
    glu libglvnd libx11 libxext libxi libxmu
)
makedepends=(
    itchio-dlagent
    imagemagick unrpa
)
provides=("$_pkgbase")
conflicts=("$_pkgbase")
options=(!debug !strip)

DLAGENTS+=("itch::/usr/bin/itchio-dlagent %u %o")

_zipname="Nekojishi-pc"

source=("$_zipname(${pkgver}).zip::itch://studioklondike/nekojishi/1172312"
        "${_pkgbase}.desktop")
sha256sums=('3a86f76dddd40ee1f1cb635dce1b325126e08fd72fa9bbc5006eaa81ef81b214'
            'a324416dd8dd1f4c56660de0570b711c1e456b51cd912780c1755cee84f60b6f')

_renpy_prune() {
    cd "$_zipname"
    rm -f Nekojishi.exe
    rm -rf lib/windows-i686
    case "$CARCH" in
        "x86_64") rm -rf lib/linux-i686   ;;
        "i686")   rm -rf lib/linux-x86_64 ;;
    esac
    rm -f lib/linux-*/zsync lib/linux-*/zsyncmake
}

build() {
    cd "$srcdir"
    (_renpy_prune)
    unrpa -m -p media "$_zipname/game/media.rpa"
    mkdir -p icons
    magick media/icon.png \
        -filter point -resize 128x128 \
        "icons/${_pkgbase}.png"
    magick media/bg/bigcat_logo_en_s.png \
        -background none -gravity center -extent 512x512 \
        "icons/${_pkgbase}_en.png"
    magick media/bg/bigcat_logo_ch_s.png \
        -background none -gravity center -extent 512x512 \
        "icons/${_pkgbase}_zh.png"
}

package() {
    install -d "$pkgdir/usr/share/$_pkgbase"
    cp -r "$srcdir/$_zipname/." "$pkgdir/usr/share/$_pkgbase"
    install -d "$pkgdir/usr/bin"
    ln -sf "../share/$_pkgbase/Nekojishi.sh" "$pkgdir/usr/bin/nekojishi"
    install -Dm644 "$srcdir/$_pkgbase.desktop" \
        "$pkgdir/usr/share/applications/$_pkgbase.desktop"
    install -Dm644 -t "$pkgdir/usr/share/pixmaps/" \
        "$srcdir/icons/$_pkgbase"{,_{en,zh}}.png
    install -Dm644 "$srcdir/$_zipname/renpy/LICENSE.txt" \
        "$pkgdir/usr/share/licenses/$pkgname/renpy/LICENSE.txt"
}

# vim: shiftwidth=4
