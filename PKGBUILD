# Maintainer: Peter Jackson <pete@peteonrails.com>
pkgname=voxtype-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Push-to-talk voice-to-text for Linux (pre-built unified 2.0 binary)"
arch=('x86_64' 'aarch64')
url="https://voxtype.io"
license=('MIT')
depends=(
    'alsa-lib'
    'curl'
    'glibc'
    'libgcc'
)
optdepends=(
    'wtype: keyboard simulation for Wayland (recommended, best CJK support)'
    'dotool: keyboard simulation with layout support (KDE/GNOME compatible)'
    'ydotool: keyboard simulation fallback (X11/TTY support)'
    'wl-clipboard: clipboard support'
    'libnotify: desktop notifications'
    'pipewire: audio server (recommended)'
    'pipewire-alsa: ALSA compatibility for PipeWire (required if using PipeWire)'
    'pulseaudio: audio server (alternative to PipeWire)'
    'vulkan-icd-loader: GPU acceleration via Vulkan (auto-detected at runtime)'
    'ollama: local AI summarization for meeting mode'
    'gtk4-layer-shell: runtime for the GTK4 on-screen mic visualizer (voxtype-osd-gtk4)'
    'gtk4: the meeting/settings window on desktops without Quickshell (voxtype-meetings-gtk4)'
    'quickshell: Quickshell-based OSD and meeting frontend (opt in via [osd] frontend = "quickshell")'
)
provides=('voxtype')
conflicts=('voxtype' 'voxtype-bin-rc' 'voxtype-git')
backup=('etc/voxtype/config.toml')
install=voxtype-bin.install
validpgpkeys=(
    # Peter Jackson's offline maintainer primary. Signs the source tarball and
    # cross-signed the CI primary below.
    'E79F5BAF8CD51A806AA27DBB7DA2709247D75BC6'
    # Voxtype CI release signing primary (cross-signed by E79F5BAF...).
    # Signs every prebuilt release binary from v0.7.5 on.
    '9CCF7915B750CAE8B095ED1AA3FC9F33FD209279'
)

_github="https://github.com/peteonrails/voxtype/releases/download/v${pkgver}"

source=(
    "voxtype-${pkgver}.tar.gz::https://github.com/peteonrails/voxtype/archive/refs/tags/v${pkgver}.tar.gz"
    "voxtype-${pkgver}.tar.gz.asc::${_github}/voxtype-${pkgver}.tar.gz.asc"
)

source_x86_64=(
    "voxtype-${pkgname}-${pkgver}-x86_64::${_github}/voxtype-${pkgver}-linux-x86_64"
    "voxtype-${pkgname}-${pkgver}-x86_64.asc::${_github}/voxtype-${pkgver}-linux-x86_64.asc"
    "voxtype-${pkgname}-${pkgver}-x86_64-osd::${_github}/voxtype-${pkgver}-linux-x86_64-osd"
    "voxtype-${pkgname}-${pkgver}-x86_64-osd.asc::${_github}/voxtype-${pkgver}-linux-x86_64-osd.asc"
    "voxtype-${pkgname}-${pkgver}-x86_64-osd-gtk4::${_github}/voxtype-${pkgver}-linux-x86_64-osd-gtk4"
    "voxtype-${pkgname}-${pkgver}-x86_64-osd-gtk4.asc::${_github}/voxtype-${pkgver}-linux-x86_64-osd-gtk4.asc"
    "voxtype-${pkgname}-${pkgver}-x86_64-osd-quickshell::${_github}/voxtype-${pkgver}-linux-x86_64-osd-quickshell"
    "voxtype-${pkgname}-${pkgver}-x86_64-osd-quickshell.asc::${_github}/voxtype-${pkgver}-linux-x86_64-osd-quickshell.asc"
    "voxtype-${pkgname}-${pkgver}-x86_64-audio-bridge::${_github}/voxtype-${pkgver}-linux-x86_64-audio-bridge"
    "voxtype-${pkgname}-${pkgver}-x86_64-audio-bridge.asc::${_github}/voxtype-${pkgver}-linux-x86_64-audio-bridge.asc"
    "voxtype-${pkgname}-${pkgver}-x86_64-meetings-gtk4::${_github}/voxtype-${pkgver}-linux-x86_64-meetings-gtk4"
    "voxtype-${pkgname}-${pkgver}-x86_64-meetings-gtk4.asc::${_github}/voxtype-${pkgver}-linux-x86_64-meetings-gtk4.asc"
)

source_aarch64=(
    "voxtype-${pkgname}-${pkgver}-aarch64::${_github}/voxtype-${pkgver}-linux-aarch64"
    "voxtype-${pkgname}-${pkgver}-aarch64.asc::${_github}/voxtype-${pkgver}-linux-aarch64.asc"
    "voxtype-${pkgname}-${pkgver}-aarch64-osd::${_github}/voxtype-${pkgver}-linux-aarch64-osd"
    "voxtype-${pkgname}-${pkgver}-aarch64-osd.asc::${_github}/voxtype-${pkgver}-linux-aarch64-osd.asc"
    "voxtype-${pkgname}-${pkgver}-aarch64-osd-gtk4::${_github}/voxtype-${pkgver}-linux-aarch64-osd-gtk4"
    "voxtype-${pkgname}-${pkgver}-aarch64-osd-gtk4.asc::${_github}/voxtype-${pkgver}-linux-aarch64-osd-gtk4.asc"
    "voxtype-${pkgname}-${pkgver}-aarch64-osd-quickshell::${_github}/voxtype-${pkgver}-linux-aarch64-osd-quickshell"
    "voxtype-${pkgname}-${pkgver}-aarch64-osd-quickshell.asc::${_github}/voxtype-${pkgver}-linux-aarch64-osd-quickshell.asc"
    "voxtype-${pkgname}-${pkgver}-aarch64-audio-bridge::${_github}/voxtype-${pkgver}-linux-aarch64-audio-bridge"
    "voxtype-${pkgname}-${pkgver}-aarch64-audio-bridge.asc::${_github}/voxtype-${pkgver}-linux-aarch64-audio-bridge.asc"
    "voxtype-${pkgname}-${pkgver}-aarch64-meetings-gtk4::${_github}/voxtype-${pkgver}-linux-aarch64-meetings-gtk4"
    "voxtype-${pkgname}-${pkgver}-aarch64-meetings-gtk4.asc::${_github}/voxtype-${pkgver}-linux-aarch64-meetings-gtk4.asc"
)

sha256sums=(
    '9362ca5f6870f6ce2dc68041c471ebce458007f065f69a03e0f3d331e9c5c677'
    'SKIP'
)

sha256sums_x86_64=(
    '34e097e00f46ffc45d16fbbd5511cf931986159349102cecc4c90f6782ba91de'
    'SKIP'
    '3a25d853f8e793fcbb0418c93e23647f5f74e783cda5cf78ccaae069b00f9ecc'
    'SKIP'
    '0fc9deda1442fa6526682bc8b95d115630ff413e61b113bdecf607eb08289b8e'
    'SKIP'
    'ac18d933298135abe9494ec4a97858d9ca0bdfa53c5445ec1efd30231265d14a'
    'SKIP'
    '9b87481bde13687daffbd78ba80e0d7983df78130a79d26778597da8bf9ac233'
    'SKIP'
    '78c3950b6e19260e062a03211f09b50d05698a8908b6117ef36d3e5f774c984a'
    'SKIP'
)

sha256sums_aarch64=(
    '7f820d448fd50e603751a5ae7bc6c52dedde3b2ea82817991b0c9e552e8243b4'
    'SKIP'
    '6246af1309cebdfca3a41ec5212a25cc467aceb5deda56510a7ae3789f98f22c'
    'SKIP'
    '0447fa12f9568b8894916938803a9712ca94f837cedd643912087fdedf5d0376'
    'SKIP'
    'd3fa7f5e6cda247fdd481ac6367bad32f45322881e423b1edfb0581c544dd035'
    'SKIP'
    'd4e763b9ec4992da13c7297599be6baad4e01a15d6995ef506e0b70ee475ad01'
    'SKIP'
    'f618d5397318c2121b68cf31164a347caa832a52c897ab2d30571f4a36f205f6'
    'SKIP'
)

package() {
    local src="$srcdir/voxtype-${pkgname}-${pkgver}-${CARCH}"
    local tree="$srcdir/voxtype-${pkgver}"

    # Install unified 2.0 binary at /usr/lib/voxtype/voxtype; post_install and
    # post_upgrade link /usr/bin/voxtype -> /usr/lib/voxtype/voxtype.
    # Keeping /usr/bin/voxtype out of the package manifest prevents pacman
    # file-conflict errors when upgrading from 1.x packages where /usr/bin/voxtype
    # was an untracked symlink or wrapper script created in post_install.
    install -Dm755 "${src}" "$pkgdir/usr/lib/voxtype/voxtype"

    # Companion binaries: OSD launcher + frontends + GTK4 meetings/settings window
    install -Dm755 "${src}-osd" "$pkgdir/usr/lib/voxtype/voxtype-osd"
    install -Dm755 "${src}-osd-gtk4" "$pkgdir/usr/lib/voxtype/voxtype-osd-gtk4"
    install -Dm755 "${src}-osd-quickshell" "$pkgdir/usr/lib/voxtype/voxtype-osd-quickshell"
    install -Dm755 "${src}-meetings-gtk4" "$pkgdir/usr/lib/voxtype/voxtype-meetings-gtk4"
    install -d "$pkgdir/usr/bin"
    ln -sf /usr/lib/voxtype/voxtype-osd "$pkgdir/usr/bin/voxtype-osd"

    # voxtype-audio-bridge: NDJSON sidecar for Quickshell OSD
    install -Dm755 "${src}-audio-bridge" "$pkgdir/usr/bin/voxtype-audio-bridge"

    # Native messaging host for the meeting speaker browser extension
    install -Dm755 "$tree/packaging/scripts/meeting-speaker-host" \
        "$pkgdir/usr/lib/voxtype/meeting-speaker-host"

    # Quickshell QML tree (OSD and standalone meeting view)
    install -d "$pkgdir/usr/share/voxtype"
    cp -a "$tree/quickshell" "$pkgdir/usr/share/voxtype/"
    find "$pkgdir/usr/share/voxtype/quickshell" -type f -exec chmod 644 {} +
    find "$pkgdir/usr/share/voxtype/quickshell" -type d -exec chmod 755 {} +

    # Omarchy Settings plugin in versioned layout: io.voxtype.settings/<version>/Panel.qml
    bash "$tree/scripts/stage-omarchy-plugin.sh" \
        "$tree/omarchy-plugin" \
        "$pkgdir/usr/share/voxtype/omarchy-plugin"
    local _plugin="$pkgdir/usr/share/voxtype/omarchy-plugin/io.voxtype.settings"
    if [[ ! -f $_plugin/$pkgver/Panel.qml ]] ||
        ! grep -q "\"version\"[[:space:]]*:[[:space:]]*\"$pkgver\"" "$_plugin/manifest.json"; then
        printf '==> ERROR: voxtype-bin: Omarchy plugin manifest does not match version %s\n' \
            "$pkgver" >&2
        return 1
    fi

    # OSD style packages, recipes, and browser extension
    install -d "$pkgdir/usr/share/voxtype/osd" \
        "$pkgdir/usr/share/voxtype/osd-recipes" \
        "$pkgdir/usr/share/voxtype/browser-extension"
    cp -a "$tree/examples/osd-packages/." "$pkgdir/usr/share/voxtype/osd/"
    find "$pkgdir/usr/share/voxtype/osd" -type f -exec chmod 644 {} +
    find "$pkgdir/usr/share/voxtype/osd" -type d -exec chmod 755 {} +
    cp -a "$tree/examples/osd-recipes/." "$pkgdir/usr/share/voxtype/osd-recipes/"
    find "$pkgdir/usr/share/voxtype/osd-recipes" -type f -exec chmod 644 {} +
    find "$pkgdir/usr/share/voxtype/osd-recipes" -type d -exec chmod 755 {} +
    cp -a "$tree/browser-extension/extension/." "$pkgdir/usr/share/voxtype/browser-extension/"
    find "$pkgdir/usr/share/voxtype/browser-extension" -type f -exec chmod 644 {} +
    find "$pkgdir/usr/share/voxtype/browser-extension" -type d -exec chmod 755 {} +

    # Desktop entries, terminal launcher, and icons
    install -Dm755 "$tree/packaging/scripts/voxtype-configure-launcher" \
        "$pkgdir/usr/bin/voxtype-configure-launcher"
    install -Dm644 "$tree/packaging/voxtype-configure.desktop" \
        "$pkgdir/usr/share/applications/voxtype-configure.desktop"
    install -Dm644 "$tree/packaging/voxtype.desktop" \
        "$pkgdir/usr/share/applications/voxtype.desktop"
    install -Dm644 "$tree/packaging/voxtype-meetings.desktop" \
        "$pkgdir/usr/share/applications/voxtype-meetings.desktop"
    install -Dm644 "$tree/assets/icon.svg" \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/voxtype.svg"
    install -Dm644 "$tree/assets/icon.png" \
        "$pkgdir/usr/share/icons/hicolor/128x128/apps/voxtype.png"

    # Default configuration and systemd user service
    install -Dm644 "$tree/config/default.toml" "$pkgdir/etc/voxtype/config.toml"
    install -Dm644 "$tree/packaging/systemd/voxtype.service" \
        "$pkgdir/usr/lib/systemd/user/voxtype.service"

    # Documentation and license
    install -Dm644 "$tree/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "$tree/THIRD_PARTY.md" "$pkgdir/usr/share/doc/$pkgname/THIRD_PARTY.md"
    install -Dm644 "$tree/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Shell completions
    install -Dm644 "$tree/packaging/completions/voxtype.bash" \
        "$pkgdir/usr/share/bash-completion/completions/voxtype"
    install -Dm644 "$tree/packaging/completions/voxtype.zsh" \
        "$pkgdir/usr/share/zsh/site-functions/_voxtype"
    install -Dm644 "$tree/packaging/completions/voxtype.fish" \
        "$pkgdir/usr/share/fish/vendor_completions.d/voxtype.fish"
}
