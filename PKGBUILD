# Maintainer: Kosava <https://github.com/Kosava>

pkgname=wavewm
pkgver=0.3.0
pkgrel=1
pkgdesc="Lightweight X11 window manager in Rust with a settings app, desktop widgets, launcher, lock screen and notifications"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosava/WaveWM"
license=('GPL-3.0-or-later')
provides=('linuxwm')
conflicts=('linuxwm')
depends=(
    'gcc-libs' 'glibc'
    'cairo' 'pango' 'glib2' 'fontconfig'           # drawing: WM, lock screen, notifications, capture dialog
    'libxcb' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon-x11'   # X11 (wavewm-capture loads the last three at run time)
    'qt6-base' 'qt6-declarative'                    # wavewm-settings, -desktop, -menu, -polkit (Qt 6 + QML)
    'qt6-svg'                                       # SVG icons (Papirus, Adwaita, …) on the desktop and in the menu
    'pam'                                           # wavewm-lock: password check (libpam is loaded at run time)
    'polkit'                                        # wavewm-polkit (libpolkit-agent-1)
    'dbus'                                          # wavewm-notify: org.freedesktop.Notifications
    'xorg-xprop'                                    # the settings app tells the WM to reload
    'xorg-xinput' 'xorg-setxkbmap'                  # mouse (libinput) and keyboard layout settings
    'curl'                                          # weather (Open-Meteo) for the launcher and the widget
    'xdg-utils'                                     # xdg-open: opening files from the desktop
    'procps-ng'                                     # pgrep/pkill: the WM starts and stops wavewm-desktop
    'hicolor-icon-theme'                            # wavewm.svg application icon
    'wavepanel-qt'                                  # the panel (taskbar, tray, menu), started from the default autostart
)
optdepends=(
    'xorg-server: the X server for the session'
    'xorg-xinit: startx (without a display manager)'
    'xorg-server-xephyr: try WaveWM in a window without logging out'
    'picom: transparency and shadows'
    'xss-lock: lock on screen blank and suspend (xss-lock -- wavewm-lock)'
    'ffmpeg: screen recording (Ctrl+Print, wavewm --record)'
    'xclip: copy screenshots to the clipboard ([screenshot] copy = true)'
    'qt6ct: Qt application theme (Settings → Qt and GTK)'
    'kvantum: Kvantum style for Qt applications'
    'qt6-imageformats: WebP wallpaper thumbnails in Settings'
    'papirus-icon-theme: recommended icon theme'
    'adwaita-icon-theme: icon theme fallback'
    'inter-font: recommended UI font'
    'noto-fonts-emoji: colored weather symbols when the icon theme has none'
    'libcanberra: sound at the end of a Pomodoro phase (or paplay from libpulse)'
    'sound-theme-freedesktop: the "complete" sound for Pomodoro'
    'libnotify: notify-send for scripts (wavewm-notify --send works without it)'
    'network-manager-applet: nm-applet in autostart'
)
makedepends=('cargo' 'cmake' 'pkgconf')
backup=('etc/pam.d/wavewm-lock')
install=wavewm.install
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# For a new tag: `updpkgsums && makepkg --printsrcinfo > .SRCINFO`
sha256sums=('70da491472ece8478286599ed8704278500ca4d3b5e551a5836fdc9f642fc6ef')
# GitHub names the folder after the repository (WaveWM-0.3.0 or wavewm-0.3.0)
_cd() { cd "$srcdir"/[Ww]ave[Ww][Mm]-"$pkgver"; }

prepare() {
    _cd
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    _cd
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p wm-core -p wm-capture -p wm-lock -p wm-notify

    # Qt 6 / QML programs; CMAKE_BUILD_TYPE=None keeps makepkg's CFLAGS/CXXFLAGS
    cmake -S settings -B build/settings -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build/settings
    cmake -S desktop -B build/desktop -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr \
        -DWAVEWM_REQUIRE_POLKIT=ON
    cmake --build build/desktop
}

check() {
    _cd
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release --workspace --exclude wm-capture
    QT_QPA_PLATFORM=offscreen build/settings/settings_tests
    QT_QPA_PLATFORM=offscreen build/desktop/desktop_tests
}

package() {
    _cd
    install -Dm755 -t "$pkgdir/usr/bin" \
        target/release/wavewm target/release/wavewm-capture \
        target/release/wavewm-lock target/release/wavewm-notify
    DESTDIR="$pkgdir" cmake --install build/settings
    DESTDIR="$pkgdir" cmake --install build/desktop

    # session
    install -Dm755 packaging/wavewm-session "$pkgdir/usr/bin/wavewm-session"
    install -Dm644 packaging/wavewm.desktop "$pkgdir/usr/share/xsessions/wavewm.desktop"
    install -Dm644 packaging/wavewm-lock.pam "$pkgdir/etc/pam.d/wavewm-lock"

    # default language for installers (Calamares) and distribution images
    install -Dm755 packaging/wavewm-set-default-language "$pkgdir/usr/bin/wavewm-set-default-language"
    install -Dm644 packaging/calamares/shellprocess@wavewm-language.conf \
        "$pkgdir/usr/share/wavewm/calamares/shellprocess@wavewm-language.conf"

    # themes shared by the WM, the panel and the settings app; artwork
    install -Dm644 data/themes.toml "$pkgdir/usr/share/wavewm/themes.toml"
    install -Dm644 data/branding/wavewm.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/wavewm.svg"
    install -Dm644 -t "$pkgdir/usr/share/backgrounds/wavewm" data/wallpapers/*.jpg

    # documentation and license
    install -Dm644 -t "$pkgdir/usr/share/doc/wavewm" README.md CHANGELOG.md docs/WaveWM.md
    install -Dm644 packaging/calamares/README.md "$pkgdir/usr/share/doc/wavewm/calamares.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # old name: scripts and WavePanel configs that call `linuxwm-lock` keep working
    ln -s wavewm-lock "$pkgdir/usr/bin/linuxwm-lock"
}
