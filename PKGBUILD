# Maintainer: danalec
# Portable builds only in rgy-search-bin; never detect builder CPU in package().
pkgname=rgy-search-bin
install='rgy-search-bin.install'
pkgver=0.9.2
pkgrel=1
pkgdesc="Whole-filesystem name search and content search in one stack (portable binary release)"
arch=('x86_64' 'aarch64')
url="https://github.com/danalec/rgy"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs')
optdepends=(
    'freetype2: crisp FreeType font rendering in rgxy (otherwise 8x8 bitmap fallback)'
    'libxkbcommon: native Wayland keyboard layout and modifier support in rgxy'
    'wl-clipboard: clipboard copy/paste support in rgxy on Wayland'
    'libx11: X11 / XWayland fallback backend for rgxy'
    'zenity: native Save/Open file dialogs in the CAS pane'
    'kdialog: alternative Save/Open file dialogs on KDE'
    'xdg-utils: open and reveal files with xdg-open'
    'fontconfig: system font discovery for the CAS font picker'
    'libglvnd: optional hardware-accelerated 2D/3D plots (calc.plot_gpu = true)'
    'mesa: OpenGL/EGL drivers for optional GPU plots (calc.plot_gpu = true)'
    'xdg-desktop-portal: Wayland GlobalShortcuts portal backend (KDE, GNOME, Hyprland)'
)
provides=('rgy-search')
conflicts=('rgy-search' 'rgy-search-avx2-bin' 'rgy-search-znver4-bin' 'rgy-search-git')
options=('!strip' '!debug')
source_x86_64=('rgy-v0.9.2-x86_64-linux.tar.gz::https://github.com/danalec/rgy/releases/download/rgy-v0.9.2/rgy-v0.9.2-x86_64-linux.tar.gz')
sha256sums_x86_64=('2bf304b035de7783d2fd8152ea18bd6481cae042a24676c206a9df47e450e5cb')
source_aarch64=('rgy-v0.9.2-aarch64-linux.tar.gz::https://github.com/danalec/rgy/releases/download/rgy-v0.9.2/rgy-v0.9.2-aarch64-linux.tar.gz')
sha256sums_aarch64=('46ba39bc66732d89457495e41627828cd0a25cedf687ba4dbcb408ed8e003d6b')

package() {
    cd "${srcdir}"
    install -Dm755 searchctl "${pkgdir}/usr/bin/searchctl"
    install -Dm755 searchd "${pkgdir}/usr/bin/searchd"
    install -Dm755 rgy-autostart "${pkgdir}/usr/bin/rgy-autostart"
    install -Dm755 rgxy "${pkgdir}/usr/bin/rgxy"
    ln -s searchctl "${pkgdir}/usr/bin/rgy"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 MANUAL.md "${pkgdir}/usr/share/doc/${pkgname}/MANUAL.md"
    install -Dm644 FORMATS.md "${pkgdir}/usr/share/doc/${pkgname}/FORMATS.md"
    if [[ -f PRIVACY.md ]]; then
        install -Dm644 PRIVACY.md "${pkgdir}/usr/share/doc/${pkgname}/PRIVACY.md"
    fi
    if [[ -d docs ]]; then
        install -d "${pkgdir}/usr/share/doc/${pkgname}/docs"
        cp -a docs/. "${pkgdir}/usr/share/doc/${pkgname}/docs/"
    fi
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 LICENSE-COMMERCIAL "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-COMMERCIAL"
    install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
    install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
    install -Dm644 packaging/linux/rgxy.desktop "${pkgdir}/usr/share/applications/rgxy.desktop"
    install -Dm644 packaging/linux/rgxy.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/rgxy.png"
    install -Dm644 packaging/linux/rgy-tabfilter.xml "${pkgdir}/usr/share/mime/packages/rgy-tabfilter.xml"
    install -Dm644 packaging/linux/rgy-tabfilter.svg "${pkgdir}/usr/share/icons/hicolor/scalable/mimetypes/application-x-rgy-tabfilter.svg"
    install -Dm644 packaging/linux/rgy-searchd.service "${pkgdir}/usr/lib/systemd/user/rgy-searchd.service"
    install -Dm644 packaging/linux/rgy-searchd.socket "${pkgdir}/usr/lib/systemd/user/rgy-searchd.socket"
    install -Dm644 packaging/linux/man/rgy.1 "${pkgdir}/usr/share/man/man1/rgy.1"
    install -Dm644 packaging/linux/man/searchd.1 "${pkgdir}/usr/share/man/man1/searchd.1"
    install -Dm644 packaging/linux/man/rgxy.1 "${pkgdir}/usr/share/man/man1/rgxy.1"
    install -Dm644 packaging/linux/man/rgy-autostart.1 "${pkgdir}/usr/share/man/man1/rgy-autostart.1"
    install -Dm644 packaging/linux/completions/rgy.bash "${pkgdir}/usr/share/bash-completion/completions/rgy"
    install -Dm644 packaging/linux/completions/_rgy "${pkgdir}/usr/share/zsh/site-functions/_rgy"
    install -Dm644 packaging/linux/completions/rgy.fish "${pkgdir}/usr/share/fish/vendor_completions.d/rgy.fish"
}
