# Maintainer: taxin-404 <taxin404@duck.com>
pkgname=affinity-bin
pkgver=3.3.3_7
pkgrel=1
pkgdesc="Affinity Photo/Designer/Publisher running via Wine (AppImage, unofficial - Serif is not affiliated)"
arch=('x86_64')
url="https://github.com/ryzendew/Linux-Affinity-Installer"
license=('custom')
options=('!strip' '!debug')  # AppImage = ELF stub + appended squashfs; stripping destroys it
depends=('fuse2' 'zenity')
optdepends=('opencl-driver: OpenCL acceleration (e.g. intel-compute-runtime)')
provides=('affinity')
conflicts=('affinity')
install=affinity-bin.install
# Assets do not always follow ${pkgver}: v3.3.0 was
# Affinity-3.3.0.4850-x86_64.AppImage and v3.3.1 was
# Affinity-3.3.1.4940-x86_64-optimized.AppImage (both embedding Serif's build
# number), while v3.3.3-6 and v3.3.3-7 are Affinity-3.3.3-<build>-x86_64.AppImage
# with no Serif build number at all. The tag uses '-' where pkgver uses '_'.
# Re-check the release's asset list when bumping. The sha256 matches the digest
# GitHub publishes next to the asset.
source=("${pkgname}-${pkgver}.AppImage::https://github.com/ryzendew/Linux-Affinity-Installer/releases/download/3.3.3-7/Affinity-3.3.3-7-x86_64.AppImage")
sha256sums=('a1eee745da2c48aa82a15488e7a77c789e7ca49dac95387357282962f2574541')

prepare() {
    chmod +x "${srcdir}/${pkgname}-${pkgver}.AppImage"
    cd "${srcdir}"

    # Remove any leftover extraction from a previous build so
    # --appimage-extract doesn't choke on an existing squashfs-root
    # or create squashfs-root-1, squashfs-root-2, etc.
    rm -rf squashfs-root

    ./"${pkgname}-${pkgver}.AppImage" --appimage-extract affinity.desktop
    # 3.3.3 moved the icon out of usr/share/icons/hicolor/scalable/apps/ to the
    # AppImage root, where .DirIcon points at it.
    ./"${pkgname}-${pkgver}.AppImage" --appimage-extract affinity.svg

    if [ ! -f "${srcdir}/squashfs-root/affinity.desktop" ]; then
        echo "ERROR: failed to extract affinity.desktop from the AppImage" >&2
        exit 1
    fi

    if [ ! -f "${srcdir}/squashfs-root/affinity.svg" ]; then
        echo "ERROR: failed to extract affinity.svg from the AppImage" >&2
        exit 1
    fi

    # Upstream's Comment text changes between releases; keep one fixed wording
    # instead of matching whatever sentence a given asset happens to ship.
    sed -i 's/^Comment=.*/Comment=A powerful Affinity application./' \
        "${srcdir}/squashfs-root/affinity.desktop"
}

package() {
    install -Dm755 "${srcdir}/${pkgname}-${pkgver}.AppImage" \
        "${pkgdir}/opt/affinity/affinity.AppImage"

    install -d "${pkgdir}/usr/bin"
    ln -s /opt/affinity/affinity.AppImage "${pkgdir}/usr/bin/affinity"

    install -Dm644 "${srcdir}/squashfs-root/affinity.desktop" \
        "${pkgdir}/usr/share/applications/affinity.desktop"

    install -Dm644 "${srcdir}/squashfs-root/affinity.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/affinity.svg"

    install -Dm644 /dev/stdin "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE" <<'EOF'
This package provides installation scripts/configuration for running the
proprietary Affinity software (by Serif (Europe) Ltd.) on Linux via Wine.

This project is not affiliated with, endorsed by, or associated with
Serif (Europe) Ltd. Users must have a valid Affinity license to use the
software installed by this package.

Upstream project: https://github.com/ryzendew/Linux-Affinity-Installer
EOF
}
