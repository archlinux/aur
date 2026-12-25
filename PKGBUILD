# 86Box-Enhanced: 86Box with the VM Manager's preset Wizard, built from git.
#
# Like 86box-enhanced, it installs next to Arch's 86box: /opt/86box-enhanced, the command
# 86box-enhanced, its own desktop entry and icons. By default it builds the GitHub repository's
# master branch; to build a local checkout or another branch:
#
#   ENHANCED_REPO=/path/to/86Box-Enhanced ENHANCED_REF=branch=preset-wizard makepkg
#
# ENHANCED_REF is a makepkg git fragment: branch=NAME, tag=NAME or commit=SHA.

pkgname=86box-enhanced-git
pkgver=7.0.r30398.gf7e61a87a
pkgrel=1
pkgdesc='86Box with a visual preset Wizard: an emulator for classic IBM PC clones'
arch=('x86_64' 'aarch64')
url='https://github.com/akitaonrails/86Box-Enhanced'
license=('GPL-2.0-or-later' 'CC-BY-4.0')
depends=('fluidsynth' 'hicolor-icon-theme' 'libarchive' 'libserialport' 'libslirp' 'openal' 'qt6-base' 'sdl3'
         'freetype2' 'glib2' 'glibc' 'libevdev' 'libglvnd' 'libpng' 'libsndfile' 'libx11' 'libxcb'
         'libxext' 'libxi' 'libxkbcommon-x11' 'libxkbcommon' 'wayland' 'zlib' 'zstd')
makedepends=('git' 'cmake>=3.21' 'ninja' 'qt6-tools' 'vde2' 'vulkan-headers')
optdepends=(
    '86box-roms: ROM files (the Wizard can also download the ROM set it was tested with)'
    'ghostscript: Printing with Generic PostScript Printer'
    'libpcap: Networking not limited to TCP/IP'
)
provides=('86box-enhanced')
conflicts=('86box-enhanced')
options=('!buildflags' '!zipman')
_repo="${ENHANCED_REPO:-https://github.com/akitaonrails/86Box-Enhanced.git}"
[[ $_repo == /* ]] && _repo="file://$_repo"
_ref="${ENHANCED_REF:-branch=master}"
_assets=6.0
source=(
    "86box-enhanced::git+${_repo}#${_ref}"
    "86box-assets-${_assets}.tgz::https://github.com/86Box/assets/archive/refs/tags/v${_assets}.tar.gz"
)
sha512sums=('SKIP'
            '6b7efda202f262aa19f8dc005ce1c9742b5920a198cdb3765da43cbae99537bf6ad1649f3adf91030817db04d669087334b4c8a1ac4683eb6eb8ce83f087c4b2')

pkgver() {
    cd 86box-enhanced
    # The fork carries no release tags: the version in CMakeLists.txt, then the commit.
    local v
    v=$(sed -n 's/^ *VERSION \([0-9.]*\)$/\1/p' CMakeLists.txt | head -1)
    printf '%s.r%s.g%s' "$v" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    LDFLAGS='-z now' cmake -S 86box-enhanced -B build --preset regular -DCMAKE_INSTALL_PREFIX=/usr \
        -DUSE_QT6=on -DRTMIDI=off -DEMU_GIT_HASH="$(git -C 86box-enhanced rev-parse --short HEAD)"
    cmake --build build
}

package() {
    DESTDIR="$srcdir/root" cmake --install build
    local root="$srcdir/root/usr/share"

    # The program and its sound assets (86Box looks for assets/ next to the executable).
    install -Dm755 "$srcdir/root/usr/bin/86Box" "$pkgdir/opt/86box-enhanced/86Box"
    install -d "$pkgdir/opt/86box-enhanced/assets"
    cp -a "$srcdir/assets-${_assets}/sounds" "$pkgdir/opt/86box-enhanced/assets/"
    install -d "$pkgdir/usr/bin"
    printf '#!/bin/sh\nexec /opt/86box-enhanced/86Box "$@"\n' > "$pkgdir/usr/bin/86box-enhanced"
    chmod 755 "$pkgdir/usr/bin/86box-enhanced"

    # 86box's names (net.86box.86Box) are left to it.
    install -d "$pkgdir/usr/share/applications"
    sed -e 's/^Name=86Box$/Name=86Box-Enhanced/' -e 's/^Exec=86Box/Exec=86box-enhanced/' \
        -e 's/^Icon=.*/Icon=86box-enhanced/' "$root/applications/net.86box.86Box.desktop" \
        > "$pkgdir/usr/share/applications/86box-enhanced.desktop"
    local icon
    for icon in "$root"/icons/hicolor/*/apps/net.86box.86Box.png; do
        install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/$(basename "$(dirname "$(dirname "$icon")")")/apps/86box-enhanced.png"
    done
}
