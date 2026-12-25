# Maintainer: Reyansh Raj Mishra <reyanshrajmishra8@gmail.com>
pkgname=shield-cleaner
pkgver=2.0.0
pkgrel=1
pkgdesc="SHIELD-Intelligence Cleaner - safe system maintenance tool for Arch Linux by SHIELD Intelligence"
arch=('any')
url="https://shieldintelligence.in"
license=('MIT')
depends=('bash' 'coreutils' 'findutils' 'gawk' 'grep' 'pacman' 'procps-ng' 'sed' 'systemd' 'util-linux')
optdepends=('pacman-contrib: paccache for conservative pacman cache pruning (fallback: pacman -Sc)'
            'sudo: required for pacman, journal, temp and snap cleanup when not root'
            'yay: for AUR cache cleaning'
            'npm: for npm cache cleaning'
            'pnpm: for pnpm store pruning'
            'bun: for Bun cache cleaning'
            'gradle: for Gradle cache cleaning'
            'flatpak: for unused Flatpak runtime removal'
            'snapd: for disabled Snap revision removal'
            'glib2: gio trash emptying (XDG fallback included)'
            'ncurses: clear command for the interactive header (cosmetic, graceful without)')
source=("shield-cleaner.sh"
        "LICENSE")
sha256sums=('c2675cb698615d782c54e426c63780d9918a9991a5f7ded260199cd70271dae0'
            '19c602dd2a18e02590e4f99cb0917abd819fe2c360bea72fd237a59ae25d5596')

package() {
    # Install the main script
    install -Dm755 "${srcdir}/shield-cleaner.sh" "${pkgdir}/usr/bin/shield-cleaner"
    
    # Install license
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
