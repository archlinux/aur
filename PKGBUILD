# Maintainer: Ismaïl Bahloul

# Installs the `touchdesigner` command and what it needs. TouchDesigner itself, its
# Wine prefix and the Proton build are installed in the user's home by
# `touchdesigner install`, the same code as the curl one-liner.
pkgname=touchdesigner-linux
pkgver=2.2.1
pkgrel=1
pkgdesc="Run TouchDesigner on Linux"
arch=('any')
url="https://github.com/ismail-bahloul/TouchDesigner-Linux"
license=('custom:custom')
# python and umu-launcher, then PACMAN_PACKAGES in td_lib/distro.py (checked by the
# tests): with all of them there, `touchdesigner install` does not ask for sudo.
depends=(
    'python' 'umu-launcher'
    'curl' 'wget' 'tar' 'xz' 'zstd' 'file'
    'cabextract' 'unzip' 'p7zip' 'innoextract'
    'mesa-utils' 'vulkan-tools' 'vulkan-icd-loader'
    'lib32-vulkan-icd-loader' 'lib32-glib2' 'lib32-gcc-libs'
    'lib32-libx11' 'libx11' 'lib32-libxext' 'lib32-libxrender'
    'lib32-libxrandr' 'lib32-libxi' 'lib32-libxcursor'
    'lib32-libxfixes' 'lib32-libxinerama' 'lib32-libxxf86vm'
    'lib32-libxcomposite' 'lib32-libunwind' 'libunwind'
    'lib32-gnutls' 'lib32-freetype2' 'lib32-fontconfig'
    'lib32-alsa-lib' 'xorg-xwayland' 'xdg-utils'
)
optdepends=(
    'nvidia-utils: NVIDIA GPU acceleration'
    'lib32-nvidia-utils: NVIDIA GPU acceleration'
    'distrobox: container mode'
    'git: container mode'
)
install="${pkgname}.install"
source=(
    "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
    "touchdesigner.sh"
    "touchdesigner.desktop"
)
# SKIP: this file is inside the tarball, so it cannot hold its hash, and the two
# local files come from the same git repository as this one.
sha256sums=('SKIP' 'SKIP' 'SKIP')

package() {
    local src="${srcdir}/TouchDesigner-Linux-${pkgver}"
    local share="${pkgdir}/usr/share/touchdesigner-linux"

    install -d "$share"
    cp -r "${src}/td_lib" "${src}/Assets" "$share/"
    find "$share" -name __pycache__ -prune -exec rm -rf {} +
    install -m755 "${src}/td-install" "$share/td-install"

    install -Dm755 touchdesigner.sh "${pkgdir}/usr/bin/touchdesigner"
    ln -s ../share/touchdesigner-linux/td-install "${pkgdir}/usr/bin/td-install"

    # Starts the install. The entry written by the install has the same name, so it
    # takes the place of this one in the menu.
    install -Dm644 touchdesigner.desktop \
        "${pkgdir}/usr/share/applications/touchdesigner.desktop"
    install -Dm644 "${src}/Assets/Icons/TouchDesigner.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/touchdesigner.svg"
}
