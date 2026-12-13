# Maintainer: Vendetta1871 <conqueror.v.v.v.v.v@gmail.com>

pkgname=horizon-offline-launcher-bin
pkgver=1.4.4
pkgrel=1
pkgdesc="Launcher for Horizon (Minecraft: Java Edition 26.3 rewritten in Rust) that plays offline without a Microsoft account"
arch=('x86_64')
url="https://github.com/gerdaroot/Horizon-Offline-Launcher"
license=('MIT')
# What the binary links directly (ldd) and opens at runtime (dlopen):
# libvulkan.so.1, libEGL.so.1, libwayland-client.so.0, libwayland-egl.so.1.
# libxau/libxdmcp come in through libxcb's dependencies.
depends=(
    glibc
    libgcc
    libxkbcommon
    libxkbcommon-x11
    libxcb
    wayland
    libglvnd
    vulkan-icd-loader
)
# Launcher releases are tagged "launcher@<version>"; to update, set pkgver to
# the new tag's version and run updpkgsums.
source=(
    "https://github.com/gerdaroot/Horizon-Offline-Launcher/releases/download/launcher@${pkgver}/horizon-launcher-linux-x86_64.tar.gz"
)
sha256sums=('95c39f7669f5b150ca9b4d6ac65a576d329076b284409e012dafc726ea78ff54')

package() {
    install -Dm755 horizon-launcher "$pkgdir/usr/bin/horizon-offline-launcher"

    # The launcher writes its own menu entries and icons (launcher/src/desktop.rs;
    # packaging/linux/appimage.sh uses the same mechanism). Generating them here,
    # headless, gives the package a menu entry and icons right after install, with
    # Exec pointing at the packaged binary. The entry file names are the ones the
    # launcher writes under $XDG_DATA_HOME on first start, so those silently
    # override this one instead of appearing twice in the menu.
    local menu="$srcdir/menu"
    XDG_DATA_HOME="$menu" HORIZON_LAUNCHER_HOME="$menu/data" \
        HORIZON_LAUNCHER_DESKTOP_EXEC=/usr/bin/horizon-offline-launcher \
        "$srcdir/horizon-launcher" desktop-entry || {
        echo "error: the launcher could not generate its menu entry and icons" >&2
        return 1
    }

    install -Dm644 "$menu/applications/horizon-launcher.desktop" \
        "$pkgdir/usr/share/applications/horizon-launcher.desktop"
    install -Dm644 "$menu/applications/horizon.desktop" \
        "$pkgdir/usr/share/applications/horizon.desktop"
    install -d "$pkgdir/usr/share/icons"
    cp -R "$menu/icons/hicolor" "$pkgdir/usr/share/icons/hicolor"
}
