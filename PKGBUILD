# Maintainer: Moritz Schaal <22978275+murkl@users.noreply.github.com>
# Stamped by aur/release.sh at a release, which fills the placeholders.

pkgname=d2launcher
pkgver=5.3.1
pkgrel=1
pkgdesc='Diablo II launcher for Linux, with Median XL, tweaks and Wine'
# The Wine it downloads is x86_64.
arch=('x86_64')
url='https://github.com/murkl/d2launcher'
license=('MIT')
# What the launcher runs, then what its Wine loads for the game: windows and
# input, OpenGL, fonts and sound. No Wine of the system, no 32-bit library.
depends=(
    'bash' 'coreutils' 'curl' 'diffutils' 'hicolor-icon-theme' 'jq' 'tar' 'unzip' 'util-linux' 'xz' 'zenity' 'zip'
    'fontconfig' 'freetype2' 'libgcc' 'libpulse' 'libx11' 'libxcursor' 'libxext' 'libxi' 'libxrandr'
    'opengl-driver' 'systemd-libs'
)
optdepends=(
    'xdg-utils: opens the reference from the help button'
    'gamemode: gamemoderun as game_wrapper'
    'gamescope: gamescope as game_wrapper'
    'python: the tweak D2MXLUtils on GNOME'
    'vulkan-icd-loader: the tweak D2Stats'
    'vulkan-driver: the tweak D2Stats'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('f1ee1d56e29a847702c01f877920ba81269e452cb64ec834381d565864485375')

package() {
    cd "${pkgname}-${pkgver}"
    make DESTDIR="$pkgdir" PREFIX=/usr VERSION="$pkgver" install
}
