# Maintainer: danalec
pkgname=rgy-search-git
install='rgy-search-git.install'
pkgver=0.9.2.r0
pkgrel=1
pkgdesc="Whole-filesystem name search and content search in one stack (built from source, local SIMD)"
arch=('x86_64' 'aarch64')
url="https://github.com/danalec/rgy"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs')
makedepends=('cargo' 'rust' 'git')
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
provides=('rgy-search' 'rgy-search-bin')
conflicts=('rgy-search' 'rgy-search-bin' 'rgy-search-avx2-bin' 'rgy-search-znver4-bin')
source=('rgy::git+https://github.com/danalec/rgy.git')
sha256sums=('SKIP')
options=('!strip' '!debug')

pkgver() {
    cd "${srcdir}/rgy"
    printf '%s.r%s\n' \
        "$(git log -1 --format=%cd --date=format:%Y%m%d)" \
        "$(git rev-parse --short HEAD)"
}

_rgy_target_cpu() {
    local vendor flags
    vendor=$(grep -m1 '^vendor_id' /proc/cpuinfo 2>/dev/null | cut -d: -f2 | tr -d '[:space:]' || true)
    flags=$(grep -m1 '^flags' /proc/cpuinfo 2>/dev/null || true)
    if [[ "$CARCH" == "aarch64" ]]; then
        echo native
    elif [[ "$vendor" == "AuthenticAMD" ]] && grep -qw avx512f <<<"$flags"; then
        echo znver4
    elif grep -qw avx2 <<<"$flags"; then
        echo x86-64-v3
    else
        echo x86-64
    fi
}

build() {
    cd "${srcdir}/rgy"
    local target triple rustflags_var
    target=$(_rgy_target_cpu)
    triple="${CARCH}-unknown-linux-gnu"
    rustflags_var="CARGO_TARGET_${triple^^}_RUSTFLAGS"
    rustflags_var="${rustflags_var//-/_}"
    # Replace Arch's -flto=auto so mimalloc's C objects link cleanly under rust-lld.
    env "${rustflags_var}=-C target-cpu=${target}" \
        CARGO_BUILD_JOBS="$(nproc)" \
        MAKEFLAGS="" \
        CFLAGS="-O3 -march=${target} -pipe -fno-plt" \
        CXXFLAGS="-O3 -march=${target} -pipe -fno-plt" \
        cargo build --release --locked --workspace --target "${triple}"
}

package() {
    cd "${srcdir}/rgy"
    local out="target/${CARCH}-unknown-linux-gnu/release"
    install -Dm755 "${out}/searchctl" "${pkgdir}/usr/bin/searchctl"
    install -Dm755 "${out}/searchd" "${pkgdir}/usr/bin/searchd"
    install -Dm755 "${out}/rgy-autostart" "${pkgdir}/usr/bin/rgy-autostart"
    install -Dm755 "${out}/rgxy" "${pkgdir}/usr/bin/rgxy"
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
