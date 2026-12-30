# Maintainer: Shorin <2433516202@qq.com>

pkgname=shorin-pac-git
_pkgname=shorin-pac
pkgver=r68.ca35a76
pkgrel=1
pkgdesc="Simple fzf-based TUI to install/remove pacman, AUR and Flatpak packages on Arch, with AI-assisted AUR review and leftover cleanup"
arch=('any')
url="https://github.com/SHORiN-KiWATA/shorin-pac"
license=('GPL-3.0-or-later')
depends=('bash' 'curl' 'fzf' 'git' 'jq' 'pacman' 'sudo')
makedepends=('git')
install="${_pkgname}.install"
optdepends=(
    'flatpak: list, install and remove Flatpak apps in pac / pacr'
    'trash-cli: trash backend for leftovers when gio is not available'
    'claude-code: AI backend via the claude CLI subscription'
    'opencode: AI backend via the opencode CLI'
    'litemiyu-bin: AI backend via LiteMiyu, and import of LiteMiyu provider settings'
    'miyu: AI backend via Miyu, and import of Miyu provider settings'
    'python: read the LiteMiyu / Miyu configuration (TOML) for the import'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")

source=("git+https://github.com/SHORiN-KiWATA/shorin-pac.git")
sha256sums=('SKIP')

pkgver() {
    cd "${_pkgname}"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
    cd "${_pkgname}"

    packaging/install.sh "${pkgdir}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
