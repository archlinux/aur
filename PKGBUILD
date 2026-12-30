# Maintainer: patrickjaja <patrickjajaa@gmail.com>
# Contributor: Claude Desktop Linux Community
# Package Repository: https://github.com/patrickjaja/claude-desktop-extra

pkgname=claude-desktop-extra
pkgver=20.10192.1
pkgrel=4
# Number of the GitHub release (the -N in its tag and tarball name). Separate
# from pkgrel so a packaging-only pkgrel bump does not change the source URL.
_upstreamrel=4
pkgdesc="Claude Desktop (official Linux build) with extra features: Computer Use, custom themes, multi-profile, Quick Entry - for distros upstream does not ship"
arch=('x86_64' 'aarch64')
url="https://github.com/patrickjaja/claude-desktop-extra"
license=('custom:Claude')
# Linked or dlopened by the shipped ELFs, plus the official .deb's Depends.
# libpulse is opened at run time by Anthropic's audio module (Quick write dictation).
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2'
         'glibc' 'gtk3' 'hicolor-icon-theme' 'libcap-ng' 'libcups' 'libdrm'
         'libgcc' 'libnotify' 'libpipewire' 'libpulse' 'libseccomp' 'libsecret' 'libstdc++'
         'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes'
         'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs'
         'xdg-desktop-portal' 'xdg-utils')
# Cowork's VM deps stay optional, like the official .deb's Recommends.
optdepends=('nodejs: System Node.js for MCP extensions that require specific versions (Electron bundles Node.js as fallback)'
            'claude-code: optional pinned Claude Code CLI. NOT required - the app auto-downloads a checksum-verified CLI matching its required version. To force a system binary set CLAUDE_CODE_LOCAL_BINARY=/path/to/claude (npm i -g @anthropic-ai/claude-code)'
            'virtiofsd: Cowork agent workspace VM - shares $HOME into the guest'
            'imagemagick: Computer Use screenshot crop via convert - ONLY for the residual KDE-without-kwin-bridge spectacle tier (bundled bridges cover X11/wlroots/GNOME/KDE 6.6+)'
            'ydotool: Computer Use input on exotic Wayland compositors ONLY (non-wlroots, non-GNOME, non-KDE; requires ydotoold daemon, v1.0+) - wlroots/GNOME/KDE use the bundled bridges'
            'bubblewrap: Claude Code shell sandbox (needed with socat when an organization sandbox policy applies)'
            'socat: Claude Code shell sandbox (with bubblewrap); also a faster Quick Entry toggle via socket (~2ms vs ~25ms python3)'
            'openssh: Claude Code SSH sessions over the system ssh client (without it the built-in SSH engine is used)'
            'bluez: Hardware Buddy (Nibblet BLE pet) - the daemon Web Bluetooth talks to; without it the in-app device scan finds nothing'
            'pipewire-pulse: Quick write dictation records through a PulseAudio-compatible sound service (pulseaudio works too)'
            'gnome-keyring: credential storage backend for libsecret (KDE users: kwallet works too - upstream Recommends gnome-keyring | kwalletd)'
            'xdg-desktop-portal-gtk: portal backend for DEs without their own (GNOME/KDE ship xdg-desktop-portal-gnome/-kde) - file dialogs, screen sharing'
            'gjs: GNOME Shell search provider (Claude sessions in the Activities search; GNOME Shell already pulls it in)'
            'desktop-file-utils: refreshes the desktop entry cache (update-desktop-database) on install')
optdepends_x86_64=('qemu-system-x86: Cowork agent workspace VM (needs /dev/kvm + user in kvm group)'
                   'edk2-ovmf: Cowork agent workspace VM UEFI firmware (OVMF)')
optdepends_aarch64=('qemu-system-aarch64: Cowork agent workspace VM (needs /dev/kvm + user in kvm group)'
                    'edk2-aarch64: Cowork agent workspace VM UEFI firmware (AAVMF)')
provides=('claude-desktop')
conflicts=('claude-desktop' 'claude-desktop-bin')
# Automatic migration from the pre-relaunch package name.
replaces=('claude-desktop-bin')
install="$pkgname.install"
# One pre-patched tarball per arch holds everything; nothing is compiled here.
# The release tag is v<pkgver> for the first release of a version and
# v<pkgver>-<_upstreamrel> for a re-release; the tarball name always has the number.
_tag="v${pkgver}"
[[ $_upstreamrel == 1 ]] || _tag+="-${_upstreamrel}"
source_x86_64=("${url}/releases/download/${_tag}/claude-desktop-${pkgver}-${_upstreamrel}-linux.tar.gz")
sha256sums_x86_64=('4176a743d5e4502f31e342470949fba1e7cf5bcdce111670fa65a975c1954476')
source_aarch64=("${url}/releases/download/${_tag}/claude-desktop-${pkgver}-${_upstreamrel}-linux-aarch64.tar.gz")
sha256sums_aarch64=('8fe01691e17a03e556c67d598dc75e55366764ecad2dfb72f9c0ca625b5cb22d')
options=('!strip' '!emptydirs')

package() {
    cd "$srcdir"
    local _res="$pkgdir/usr/lib/claude-desktop/resources"

    # The official Claude Desktop tree with the patched app.asar, same prefix
    # as the .deb and .rpm.
    install -dm755 "$pkgdir/usr/lib/claude-desktop"
    cp -r claude-desktop/* "$pkgdir/usr/lib/claude-desktop/"
    # Chromium's sandbox helper is setuid; the .install hook sets root ownership.
    if [ -f "$pkgdir/usr/lib/claude-desktop/chrome-sandbox" ]; then
        chmod 4755 "$pkgdir/usr/lib/claude-desktop/chrome-sandbox"
    fi

    # Release tag and package format, read by the in-app update check.
    if [[ ! $pkgver =~ ^[0-9]+\.[0-9]+\.[0-9]+$ || ! $_upstreamrel =~ ^[1-9][0-9]*$ ]]; then
        echo "ERROR: pkgver '$pkgver' / _upstreamrel '$_upstreamrel' not in X.Y.Z / N form - cannot write the release stamp" >&2
        return 1
    fi
    printf '{"tag":"%s","format":"pacman"}\n' "$_tag" > "$_res/cdb-release.json"
    chmod 644 "$_res/cdb-release.json"

    install -Dm755 launcher/claude-desktop "$pkgdir/usr/bin/claude-desktop"
    # The file name equals the window's app_id, com.anthropic.Claude.
    install -Dm644 com.anthropic.Claude.desktop -t "$pkgdir/usr/share/applications"
    if [ -d icons/hicolor ]; then
        install -dm755 "$pkgdir/usr/share/icons"
        cp -r icons/hicolor "$pkgdir/usr/share/icons/"
    fi

    # Files that upstream's own package copies out of resources/ when it is
    # installed: the GNOME Shell search provider, the MIME types, and the polkit
    # actions of the opt-in TPM, KVM and combined Cowork access helpers.
    install -pDm644 "$_res/gnome-search-provider/com.anthropic.Claude.search-provider.ini" \
        -t "$pkgdir/usr/share/gnome-shell/search-providers"
    install -pDm644 "$_res/gnome-search-provider/com.anthropic.Claude.SearchProvider.service" \
        -t "$pkgdir/usr/share/dbus-1/services"
    install -pDm644 "$_res/linux-mime/com.anthropic.Claude.xml" -t "$pkgdir/usr/share/mime/packages"
    install -pDm644 "$_res/linux-udev/io.github.patrickjaja.claude-desktop-extra.tpm-access.policy" \
        "$_res/linux-udev/io.github.patrickjaja.claude-desktop-extra.kvm-access.policy" \
        "$_res/linux-udev/io.github.patrickjaja.claude-desktop-extra.cowork-access.policy" \
        -t "$pkgdir/usr/share/polkit-1/actions"

    install -Dm644 copyright "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# vim: set ts=4 sw=4 et:
