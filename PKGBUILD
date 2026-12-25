# Maintainer: Neal Peng <vimlinux@proton.me>

pkgname=viewrs-bin
_pkgname=viewrs
pkgver=0.2.30
pkgrel=1
pkgdesc="Minimalist, GPU-accelerated cross-platform image viewer built with Rust and GPUI"
arch=('x86_64')
url="https://github.com/pandaJS404/ViewRS"
license=('LicenseRef-MITNC-1.0')
depends=('glibc' 'gcc-libs' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb')
optdepends=('wayland: native Wayland backend'
    'vulkan-icd-loader: Vulkan rendering'
    'libglvnd: EGL/OpenGL runtime'
    'alsa-lib: audio playback'
    'fontconfig: font discovery'
    'freetype2: font rendering'
    'xdg-desktop-portal: native printing and file dialogs')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=(!strip !debug)

# 使用当前目录中的 deb 包；如需从上游下载可改为：
source=("${url}/releases/download/v${pkgver}/ViewRS-v${pkgver}-linux-x64.deb")
# source=("ViewRS-v${pkgver}-linux-x64.deb")
sha256sums=('a67003196374cc1dad9c9538d8f559993c8e8adc09ec6d062440699442f69749')

package() {
    local _deb="$srcdir/ViewRS-v${pkgver}-linux-x64.deb"
    local _work="$srcdir/_extract"

    mkdir -p "$_work/root"
    bsdtar -xf "$_deb" -C "$_work"
    bsdtar -xf "$_work/data.tar.zst" -C "$_work/root"

    install -Dm755 "$_work/root/usr/bin/viewrs" \
        "$pkgdir/usr/bin/viewrs"
    install -Dm644 "$_work/root/usr/share/applications/viewrs.desktop" \
        "$pkgdir/usr/share/applications/viewrs.desktop"
    install -Dm644 "$_work/root/usr/share/icons/hicolor/512x512/apps/viewrs.png" \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/viewrs.png"
    install -Dm644 "$_work/root/usr/share/doc/viewrs/README.md" \
        "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "$_work/root/usr/share/doc/viewrs/README.en.md" \
        "$pkgdir/usr/share/doc/$pkgname/README.en.md"
    install -Dm644 "$_work/root/usr/share/doc/viewrs/THIRD_PARTY_NOTICES.md" \
        "$pkgdir/usr/share/doc/$pkgname/THIRD_PARTY_NOTICES.md"
    install -Dm644 "$_work/root/usr/share/doc/viewrs/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    sed -i 's|^Exec=/usr/bin/viewrs|Exec=viewrs|' \
        "$pkgdir/usr/share/applications/viewrs.desktop"
}
