# nimbra-bin
# depends: DT_NEEDED union + by-name loads (libvulkan.so.1, libEGL.so.1, secret/portal/notification strings) from nimbra 0.1.62 amd64 deb, resolved against core+extra 2026-12-14
pkgname=nimbra-bin
pkgver=0.1.62
pkgrel=1
pkgdesc="A calm, fast email client"
arch=('x86_64')
url="https://nimbra.me"
license=('MIT')
depends=('ca-certificates-mozilla>=3.131.1'
         'cairo'
         'glib2'
         'gtk3'
         'libgcc'
         'libglvnd'
         'libsoup3'
         'libxcb'
         'libxkbcommon'
         'libxkbcommon-x11'
         'openssl'
         'vulkan-icd-loader'
         'webkit2gtk-4.1')
provides=('nimbra')
conflicts=('nimbra')
optdepends=('gnome-keyring: org.freedesktop.secrets credential storage'
            'kwallet: KDE Secret Service provider for credential storage'
            'xdg-desktop-portal: Background portal (open-at-login) and settings portal'
            'xdg-desktop-portal-gtk: FileChooser and settings backend on GTK desktops'
            'xdg-desktop-portal-kde: FileChooser backend on KDE Plasma'
            'xdg-desktop-portal-gnome: FileChooser and settings backend on GNOME'
            'dunst: org.freedesktop.Notifications mail alerts'
            'networkmanager: network state change notifications'
            'vulkan-radeon: AMD GPU Vulkan ICD for the wgpu renderer'
            'vulkan-intel: Intel GPU Vulkan ICD for the wgpu renderer'
            'vulkan-swrast: lavapipe software Vulkan ICD fallback for wgpu')
makedepends=('xz'
             'zstd')
source=("nimbra_${pkgver}_amd64.deb::https://github.com/nimbra-mail/desktop/releases/download/v${pkgver}/nimbra_${pkgver}_amd64.deb")
sha256sums=('fa264a9d0362ec923f1096682abd7badf765dca43a2dd670c63598f9332dfb0b')
prepare() {
    local deb="${srcdir}/nimbra_${pkgver}_amd64.deb"
    rm -rf "${srcdir}/extract"
    mkdir -p "${srcdir}/extract"
    ar x --output "${srcdir}/extract" "$deb"
    for c in "${srcdir}/extract"/control.tar.*; do tar -xf "$c" -C "${srcdir}/extract"; done
    for c in "${srcdir}/extract"/data.tar.*; do tar -xf "$c" -C "${srcdir}/extract"; done

    shipped=$(sed -n 's/^Version:[[:space:]]*//p' "${srcdir}/extract/control" | head -n 1)
    if [ "$shipped" != "$pkgver" ]; then
        printf 'payload is version %s, pkgver is %s\n' "${shipped:-unknown}" "$pkgver" >&2
        return 1
    fi
    if [ ! -x "${srcdir}/extract/usr/bin/nimbra" ]; then
        printf 'payload has no executable usr/bin/nimbra\n' >&2
        return 1
    fi
}
package() {
    install -Dm755 "${srcdir}/extract/usr/bin/nimbra" "${pkgdir}/usr/bin/nimbra"

    install -dm755 "${pkgdir}/usr/share/applications" "${pkgdir}/usr/share/icons" \
        "${pkgdir}/usr/share/metainfo" "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm644 "${srcdir}/extract/usr/share/applications/com.riangle.nimbra.desktop" \
        "${pkgdir}/usr/share/applications/com.riangle.nimbra.desktop"
    cp -a "${srcdir}/extract/usr/share/icons/hicolor" "${pkgdir}/usr/share/icons/"
    install -Dm644 "${srcdir}/extract/usr/share/metainfo/com.riangle.nimbra.metainfo.xml" \
        "${pkgdir}/usr/share/metainfo/com.riangle.nimbra.metainfo.xml"
    install -Dm644 "${srcdir}/extract/usr/share/doc/nimbra/copyright" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
