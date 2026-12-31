# Maintainer: Vikyek

pkgname=paru-wrapper
pkgver=1.3.1
pkgrel=1
pkgdesc="Enhanced paru wrapper with modular plugin hooks, local AUR repo management, and VCS migrations"
arch=('any')
url="https://github.com/Vikyek/paru-wrapper"
license=('GPL-3.0-only')
depends=(
    'paru'
    'bash'
    'python'
    'jq'
    'curl'
    'git'
    'sudo'
    'coreutils'
)
optdepends=(
    'pacman: Arch Linux package manager'
    'make: System build tools'
    'snapper: For pre/post btrfs snapshots'
    'rebuild-check: Check for packages needing rebuild'
    'paru-completion-hook: For automatic paru bash/zsh/fish completion cache generation'
    'anneal: Marking/unmarking packages in anneal queue'
    'fnm: Optional Node.js version switching for package builds'
    'namcap: Lint PKGBUILDs before building'
)
install=paru-wrapper.install

source=(
    "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)

sha256sums=(
    'SKIP'
)

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    install -Dm755 paru-wrapper "${pkgdir}/usr/bin/paru-wrapper"
    install -Dm755 paru-wrapper-gittinator "${pkgdir}/usr/lib/paru-wrapper/paru-wrapper-gittinator"
    install -Dm755 paru-wrapper-gittinator-impl "${pkgdir}/usr/lib/paru-wrapper/paru-wrapper-gittinator-impl"
    install -Dm755 pacman-wrapper "${pkgdir}/usr/bin/pacman-wrapper"
    if [[ -f scripts/fnm-makepkg ]]; then
        install -Dm755 scripts/fnm-makepkg "${pkgdir}/usr/bin/fnm-makepkg"
    fi
    install -Dm755 update_localrepo_aur.py "${pkgdir}/usr/bin/update_localrepo_aur.py"
    ln -sf update_localrepo_aur.py "${pkgdir}/usr/bin/update_mkvpkg_aur.py"
    install -Dm644 man1/paru-wrapper.1 "${pkgdir}/usr/share/man/man1/paru-wrapper.1"
    install -d "${pkgdir}/usr/lib/paru-wrapper/plugins.d"
    install -Dm755 default-plugins/*.sh "${pkgdir}/usr/lib/paru-wrapper/plugins.d/"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
