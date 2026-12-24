# Maintainer: Shorin <2433516202@qq.com>

pkgname=shorin-pac-git
_pkgname=shorin-pac
pkgver=r62.399255a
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

    # 命令直接进 /usr/bin：pac（安装）、pacr（卸载）；`pac config` 配置 AI
    install -Dm755 bin/pac "${pkgdir}/usr/bin/pac"
    install -Dm755 bin/pacr "${pkgdir}/usr/bin/pacr"

    # 共享库与提示词
    install -Dm644 lib/shorin-pac.sh "${pkgdir}/usr/lib/${_pkgname}/lib/shorin-pac.sh"
    install -Dm644 lib/aur.sh "${pkgdir}/usr/lib/${_pkgname}/lib/aur.sh"
    local f
    for f in prompts/*.md; do
        install -Dm644 "$f" "${pkgdir}/usr/lib/${_pkgname}/prompts/$(basename "$f")"
    done

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    # fish 补全
    install -dm755 "${pkgdir}/usr/share/fish/vendor_completions.d"
    cat << 'FISH' > "${pkgdir}/usr/share/fish/vendor_completions.d/pac.fish"
complete -c pac -f
complete -c pac -w pacman
complete -c pac -n '__fish_use_subcommand' -a 'config' -d 'Configure the AI provider and the AUR address'
complete -c pac -l check -s c -d 'Review AUR packages without installing'
complete -c pac -l upgrade -s u -d 'Upgrade all packages, including the AUR'
complete -c pac -l refresh -s y -d 'Refresh the AUR and Flatpak package lists'
complete -c pac -l ai -r -d 'AI provider and model for this run'
complete -c pac -l no-ai -d 'Disable AI for this run'
complete -c pac -l aur -d 'Only the AUR'
complete -c pac -l repo -d 'Only the repos'
complete -c pac -l aururl -x -a 'https://vaur.butterfly.so https://aur.archlinux.org' -d 'AUR address for this run'
complete -c pac -l save -d 'Save the address given with --aururl'
FISH
    cat << 'FISH' > "${pkgdir}/usr/share/fish/vendor_completions.d/pacr.fish"
complete -c pacr -f
complete -c pacr -n '__fish_use_subcommand' -a 'config' -d 'Configure the AI provider and the AUR address'
complete -c pacr -l clean -d 'Detect leftover files before removal'
complete -c pacr -l no-clean -d 'Do not detect leftover files'
complete -c pacr -l scan -d 'List leftover files without removing packages'
complete -c pacr -l rm -d 'Delete leftover files instead of moving them to the trash'
complete -c pacr -l ai -r -d 'AI provider and model for this run'
complete -c pacr -l no-ai -d 'Disable AI for this run'
FISH
}
