# 86Box-Enhanced from the release AppImages: the same binary the AppImage users run, unpacked into
# /opt (no FUSE needed). 86box-enhanced-git builds from source instead.
#
# It installs next to Arch's 86box rather than replacing it: the command is 86box-enhanced, and
# the desktop entry and icons have their own names. Both read the same VMs, settings and ROMs
# (~/.local/share/86Box, ~/.config/86Box).
#
# pkgver and the sha256sums are set for each release by packaging/arch/update-release.sh, which the
# release workflow runs. To package local AppImages instead:
#
#   packaging/arch/update-release.sh /path/to/86Box-Enhanced-<version>-x86_64.AppImage [aarch64 one]
#   cd packaging/arch/86box-enhanced && ENHANCED_APPIMAGE_DIR=file:///path/to makepkg

pkgname=86box-enhanced
pkgver=7.0.r30447.ga6d16dfb6
pkgrel=1
pkgdesc='86Box with a visual preset Wizard: an emulator for classic IBM PC clones'
arch=('x86_64' 'aarch64')
url='https://github.com/akitaonrails/86Box-Enhanced'
license=('GPL-2.0-or-later' 'CC-BY-4.0')
depends=('glibc' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland')
optdepends=(
    '86box-roms: ROM files (the Wizard can also download the ROM set it was tested with)'
    'ghostscript: Printing with Generic PostScript Printer'
    'libpcap: Networking not limited to TCP/IP'
)
conflicts=('86box-enhanced-git')
options=('!strip' '!debug')
_dl="${ENHANCED_APPIMAGE_DIR:-https://github.com/akitaonrails/86Box-Enhanced/releases/download/v${pkgver}}"
_assets=6.0
source=("86box-assets-${_assets}.tgz::https://github.com/86Box/assets/archive/refs/tags/v${_assets}.tar.gz")
source_x86_64=("${_dl}/86Box-Enhanced-${pkgver}-x86_64.AppImage")
source_aarch64=("${_dl}/86Box-Enhanced-${pkgver}-aarch64.AppImage")
noextract=("86Box-Enhanced-${pkgver}-x86_64.AppImage" "86Box-Enhanced-${pkgver}-aarch64.AppImage")
sha256sums=('a99c42c907291d477e0b488d4ee5dfa151ec925179746733ca19f94ae97fcc01')
sha256sums_x86_64=('f12d0ec0bcc104f97860a0b293f13a020ea28ec4a6668ab4ff9812eebe9cacd2')
sha256sums_aarch64=('d19c7b324e9ac646bc4f1aa840b6f06aa9aaa662e4b816b7518b536ec548fc86')

prepare() {
    local appimage="86Box-Enhanced-${pkgver}-${CARCH}.AppImage"
    chmod +x "$appimage"
    rm -rf squashfs-root
    "./$appimage" --appimage-extract >/dev/null
}

package() {
    local app="$pkgdir/opt/86box-enhanced"
    install -d "$pkgdir/opt"
    cp -a squashfs-root "$app"
    # The AppImage's own entries and icon links point into its root; the system's are below.
    rm -f "$app/"*.desktop "$app/"*.png "$app/.DirIcon"
    chmod -R u=rwX,go=rX "$app"
    # 86Box looks for assets/ next to its executable.
    install -d "$app/usr/bin/assets"
    cp -a "assets-${_assets}/sounds" "$app/usr/bin/assets/"

    install -d "$pkgdir/usr/bin"
    printf '#!/bin/sh\nexec /opt/86box-enhanced/AppRun "$@"\n' > "$pkgdir/usr/bin/86box-enhanced"
    chmod 755 "$pkgdir/usr/bin/86box-enhanced"

    # 86box's names (net.86box.86Box) are left to it.
    local share=squashfs-root/usr/share
    install -d "$pkgdir/usr/share/applications"
    sed -e 's/^Name=86Box$/Name=86Box-Enhanced/' -e 's/^Exec=86Box/Exec=86box-enhanced/' \
        -e 's/^Icon=.*/Icon=86box-enhanced/' "$share/applications/net.86box.86Box.desktop" \
        > "$pkgdir/usr/share/applications/86box-enhanced.desktop"
    local icon
    for icon in "$share"/icons/hicolor/*/apps/net.86box.86Box.png; do
        install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/$(basename "$(dirname "$(dirname "$icon")")")/apps/86box-enhanced.png"
    done
}
