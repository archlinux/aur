# Maintainer: Alex3236 <me@alex3236.moe>

pkgname=pineapple-notepad-bin
pkgver=2.1.1
pkgrel=1
pkgdesc="A Qt 6, KDE Framework and Scintilla-based Cross-Platform Notepad++ Alternative"
arch=('x86_64')
url="https://github.com/BLumia/pineapple-notepad"
license=('GPL-3.0-only')
options=('!debug')
depends=(
    'gcc-libs'
    'glibc'
    'kcodecs'
    'kcolorscheme'
    'kconfig'
    'kconfigwidgets'
    'kcoreaddons'
    'ki18n'
    'kiconthemes'
    'kwidgetsaddons'
    'kxmlgui'
    'qt6-5compat'
    'syntax-highlighting'
    'sonnet'
    'qt6-base'
    'hicolor-icon-theme'
)
makedepends=('patchelf')
optdepends=('breeze: Breeze widget style for Qt (recommended for best experience)')
provides=('pineapple-notepad')
conflicts=('pineapple-notepad')
source=(
    "${pkgname}-${pkgver}-deepin.deb::https://github.com/BLumia/pineapple-notepad/releases/download/${pkgver}/pineapple-notepad-deepin-crimson-x86_64-${pkgver}.deb"
    "${pkgname}-${pkgver}-debian.deb::https://github.com/BLumia/pineapple-notepad/releases/download/${pkgver}/pineapple-notepad-debian-trixie-x86_64-${pkgver}.deb"
    "LICENSE"
)
sha256sums=('37fef2276209f6e6c0e1d2c3b25a2b6b38310da9b7ea9a3d47a3845304568c6b'
            '5798641b54c421e11ee8e35bfa23b9f672042aacca5956a5057827ca6f6112e6'
            '8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903')

package() {
    cd "$srcdir"

    # Extract deepin .deb for main binary and common files
    mkdir -p deepin && cd deepin
    ar x "$srcdir/${pkgname}-${pkgver}-deepin.deb"
    tar xzf data.tar.gz
    cd "$srcdir"

    # Extract debian .deb for bundled libs (compatible with Arch Qt6)
    mkdir -p debian && cd debian
    ar x "$srcdir/${pkgname}-${pkgver}-debian.deb"
    tar xzf data.tar.gz
    cd "$srcdir"

    # Use deepin binary (no copy relocations)
    install -Dm755 deepin/usr/bin/pnotepad "$pkgdir/usr/bin/pnotepad"

    # Use debian bundled libs (resolve on Arch Qt6)
    install -dm755 "$pkgdir/usr/lib/pineapple-notepad"
    install -m755 debian/usr/lib/x86_64-linux-gnu/liblexilla.so "$pkgdir/usr/lib/pineapple-notepad/liblexilla.so"
    install -m755 debian/usr/lib/x86_64-linux-gnu/libscintilla-qt.so "$pkgdir/usr/lib/pineapple-notepad/libscintilla-qt.so"

    patchelf --set-rpath '$ORIGIN/../lib/pineapple-notepad' "$pkgdir/usr/bin/pnotepad"

    # Common files from deepin
    install -Dm644 deepin/usr/share/applications/net.blumia.pineapple-notepad.desktop "$pkgdir/usr/share/applications/net.blumia.pineapple-notepad.desktop"
    install -Dm644 deepin/usr/share/icons/hicolor/scalable/apps/net.blumia.pineapple-notepad.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/net.blumia.pineapple-notepad.svg"
    install -Dm644 deepin/usr/share/metainfo/net.blumia.pineapple-notepad.metainfo.xml "$pkgdir/usr/share/metainfo/net.blumia.pineapple-notepad.metainfo.xml"

    for lang_dir in deepin/usr/share/locale/*/; do
        lang=$(basename "$lang_dir")
        install -Dm644 "deepin/usr/share/locale/${lang}/LC_MESSAGES/pineapple-notepad.mo" \
            "$pkgdir/usr/share/locale/${lang}/LC_MESSAGES/pineapple-notepad.mo"
    done

    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
