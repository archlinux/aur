# Maintainer: Nasir A. <112448715+NasirA1991@users.noreply.github.com>
#
# Mirrors upstream's packaging/PKGBUILD (NtrpyDev/satur8), which is the
# packaging the release source archive is tested against.
#
# Upstream v0.5.1 ships what this package used to carry as patches: the KWin
# 6.8 OffscreenEffect::drawWindow ABI and Qt6 Qml include path, the KWin focus
# script's KPackageStructure, the Wine/Proton-aware running-app picker, and the
# identity black-screen fix. There is no prepare() and no local patch anymore.
pkgname=satur8
pkgver=0.5.1
pkgrel=1
pkgdesc="Per-game digital vibrance for Linux: compositor/scanout saturation boost, never injected into the game"
arch=('x86_64')
url="https://github.com/NtrpyDev/satur8"
license=('GPL-3.0-or-later')
# cmake and gcc are runtime dependencies on purpose: KWin only loads an effect
# built for its exact version, so `satur8 repair` rebuilds it after KWin updates.
depends=('fontconfig' 'freetype2' 'gcc-libs' 'glibc' 'cmake' 'gcc')
# KWin backend (effect): kwin at runtime; build needs the KDE/KWin SDK.
optdepends=('kwin: KDE Plasma Wayland backend (saturation effect)'
            'gnome-shell: GNOME Wayland backend (Shell extension)'
            'gamescope: universal fallback backend for niche compositors'
            'nvidia-settings: NVIDIA X11 Digital Vibrance backend')
# qt6-declarative is a direct build requirement: the effect's CMakeLists does
# find_package(Qt6 ... Qml), and KWin's headers include <qqmlregistration.h>.
makedepends=('rust' 'cmake' 'kwin' 'extra-cmake-modules' 'qt6-base' 'qt6-declarative' 'kcoreaddons' 'kconfig')
source=("$pkgname-v$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-v$pkgver-source.tar.gz")
sha256sums=('017d2ac3eea4f80222d25229a74426b6111bbaee1c7ced1f7993240e709bba6a')

build() {
    cd "$pkgname-$pkgver"
    cargo build --release --locked
    cmake -S assets/kwin-effect -B build-kwin -DCMAKE_BUILD_TYPE=Release \
        -DVIBRANCE_PLUGIN_INSTALL_DIR="/usr/lib/qt6/plugins/kwin/effects/plugins"
    cmake --build build-kwin
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 target/release/satur8 "$pkgdir/usr/bin/satur8"
    install -Dm755 target/release/satur8-daemon "$pkgdir/usr/bin/satur8-daemon"
    install -Dm755 target/release/satur8-tray "$pkgdir/usr/bin/satur8-tray"
    install -Dm755 target/release/satur8-gui "$pkgdir/usr/bin/satur8-gui"

    # KWin effect (system Qt plugin path, where KWin scans).
    install -Dm755 build-kwin/satur8.so \
        "$pkgdir/usr/lib/qt6/plugins/kwin/effects/plugins/satur8.so"

    # Effect source, so `satur8 repair` can rebuild it after a KWin update, and
    # the environment file that lets KWin find that per-user rebuild.
    for f in CMakeLists.txt metadata.json satur8_effect.cpp satur8_effect.h; do
        install -Dm644 "assets/kwin-effect/$f" "$pkgdir/usr/share/satur8/kwin-effect/$f"
    done
    install -Dm644 packaging/60-satur8.conf "$pkgdir/usr/lib/environment.d/60-satur8.conf"

    # KWin focus-forwarder script.
    install -d "$pkgdir/usr/share/kwin/scripts/satur8-focus"
    cp -r assets/kwin-script/. "$pkgdir/usr/share/kwin/scripts/satur8-focus/"

    # GNOME Shell extension.
    install -d "$pkgdir/usr/share/gnome-shell/extensions/satur8@satur8.github.io"
    cp -r assets/gnome-extension/satur8@satur8.github.io/. \
        "$pkgdir/usr/share/gnome-shell/extensions/satur8@satur8.github.io/"

    # gamescope fallback shader.
    install -Dm644 assets/gamescope/Satur8.fx \
        "$pkgdir/usr/share/gamescope/reshade/Shaders/Satur8.fx"

    # The shipped unit targets the per-user tarball install (~/.local/bin); for
    # the packaged install the binaries are in /usr/bin, so rewrite those paths.
    install -d "$pkgdir/usr/lib/systemd/user"
    sed 's|%h/.local/bin/|/usr/bin/|g' \
        packaging/satur8-daemon.service \
        > "$pkgdir/usr/lib/systemd/user/satur8-daemon.service"
    install -Dm644 packaging/satur8.desktop "$pkgdir/usr/share/applications/satur8.desktop"
    # App icon, named as the desktop entry's Icon= (256x256).
    install -Dm644 crates/satur8-gui/ui/icon.png \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/satur8.png"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
