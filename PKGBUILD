# Maintainer: Siiire <siiire@pm.me>
pkgname=jellium-desktop-bin
pkgver=0.r1302.f1c05fd
pkgrel=2
epoch=1
pkgdesc="An unofficial desktop client for Jellyfin"
arch=('x86_64')
url="https://github.com/andrewrabert/jellium-desktop"
license=('GPL-2.0-only')
depends=('glibc' 'libgcc' 'libstdc++' 'libglvnd' 'mesa' 'vulkan-icd-loader' 'libpulse' 'hicolor-icon-theme')
provides=('jellyfin-desktop' 'jellium-desktop')
conflicts=('jellyfin-desktop' 'jellyfin-media-player' 'jellium-desktop')
options=('!strip')
# Unmodified upstream CI builds, re-hosted because upstream has no releases and
# its CI artifacts expire and need a login (or nightly.link) to download.
_mirror="Siiire/jellium-desktop-mirror"
_appimage="jellium-desktop-${pkgver}-x86_64.AppImage"
source=("https://github.com/${_mirror}/releases/download/${pkgver}/${_appimage}")
sha256sums=('dadd76613cace781779a7982dc6f3a018b6c69f042f198f2f6a57c550c1569be')

prepare() {
    cd "$srcdir"
    rm -rf squashfs-root
    chmod +x "$_appimage"
    "./$_appimage" --appimage-extract >/dev/null

    # Normalize broken 700 directory permissions from upstream AppImage
    chmod -R u+rwX,go+rX,go-w squashfs-root

    # Fail loudly if upstream changes the line patched below
    grep -q '^export LD_LIBRARY_PATH="' squashfs-root/AppRun

    # Use system libraries first so host GPU/EGL/Vulkan drivers work
    sed -i 's|^export LD_LIBRARY_PATH="|&/usr/lib:/usr/lib/pulseaudio:|' squashfs-root/AppRun

    # Work around CEF 156 compressed CCS dmabuf modifier failure on Intel GPUs under Wayland
    sed -i '/^export LD_LIBRARY_PATH=/a export INTEL_DEBUG="${INTEL_DEBUG:+${INTEL_DEBUG},}noccs"' squashfs-root/AppRun
}

package() {
    install -d "${pkgdir}/opt/${pkgname}"
    install -d "${pkgdir}/usr/bin"
    install -d "${pkgdir}/usr/share/applications"

    cp -a "${srcdir}/squashfs-root/"* "${pkgdir}/opt/${pkgname}/"

    ln -s "/opt/${pkgname}/AppRun" "${pkgdir}/usr/bin/jellium-desktop"
    ln -s "/opt/${pkgname}/AppRun" "${pkgdir}/usr/bin/jellyfin-desktop"

    _desktop=$(find "${pkgdir}/opt/${pkgname}" -maxdepth 1 -name "*.desktop" -print -quit)
    _desktop_name=$(basename "$_desktop")
    install -Dm644 "$_desktop" "${pkgdir}/usr/share/applications/${_desktop_name}"
    sed -i "s|^Exec=[^ ]*|Exec=/usr/bin/jellium-desktop|g" "${pkgdir}/usr/share/applications/${_desktop_name}"

    if [ -d "${pkgdir}/opt/${pkgname}/usr/share/icons" ]; then
        install -d "${pkgdir}/usr/share/icons"
        cp -a "${pkgdir}/opt/${pkgname}/usr/share/icons/"* "${pkgdir}/usr/share/icons/"
        rm -rf "${pkgdir}/opt/${pkgname}/usr/share/icons"
    fi
}
