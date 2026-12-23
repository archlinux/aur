# Maintainer: patrickjaja <patrickjajaa@gmail.com>
# Contributor: Claude Desktop Linux Community
# Package Repository: https://github.com/patrickjaja/claude-desktop-extra
# (repository is being renamed to claude-desktop-extra; the old URL redirects)

pkgname=claude-desktop-extra
pkgver=19.56994.1
pkgrel=3
# Number of the GitHub release (the -N in its tag and tarball name). Separate
# from pkgrel so a packaging-only pkgrel bump does not change the source URL.
_upstreamrel=3
pkgdesc="Claude Desktop (official Linux build) with extra features: Computer Use, custom themes, multi-profile, Quick Entry - for distros upstream does not ship"
arch=('x86_64' 'aarch64')
url="https://github.com/patrickjaja/claude-desktop-extra"
license=('custom:Claude')
# Grounded in `objdump -p | grep NEEDED` of every ELF we ship (Electron 42 main
# binary, chrome_crashpad_handler, bundled virtiofsd, node-pty pty.node) plus
# the official .deb's control Depends. Notes:
# - libcap-ng + libseccomp: linked by the BUNDLED virtiofsd the official .deb
#   ships at resources/virtiofsd (we ship it at the same upstream position).
# - libsecret: dlopened by Chromium's os_crypt for keyring credential storage
#   (not in NEEDED, but genuinely required — upstream declares libsecret-1-0).
# - libnotify, libdrm, xdg-utils, xdg-desktop-portal: mirror upstream Depends.
# - systemd-libs (libudev) and gcc-libs (libstdc++ for pty.node) are linked but
#   missing from most third-party Electron PKGBUILDs.
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'gcc-libs' 'glib2'
         'glibc' 'gtk3' 'hicolor-icon-theme' 'libcap-ng' 'libcups' 'libdrm'
         'libnotify' 'libpipewire' 'libseccomp' 'libsecret' 'libx11' 'libxcb' 'libxcomposite'
         'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa'
         'nspr' 'nss' 'pango' 'systemd-libs' 'xdg-desktop-portal' 'xdg-utils')
# Cowork's VM deps (QEMU + UEFI firmware + virtiofsd) mirror the official Claude
# Desktop .deb's Recommends — kept soft (optdepends), so we stay close to
# upstream and don't force ~400 MB of QEMU on Chat/Code-only installs. The
# firmware package is arch-specific (edk2-ovmf on x86_64, edk2-aarch64 on
# aarch64); qemu-system-x86 / qemu-system-aarch64 ship the matching emulator
# (NOT qemu-base — it has no emulator binary and is x86_64-only). /dev/kvm
# access still needs the user in the `kvm` group.
optdepends=('nodejs: System Node.js for MCP extensions that require specific versions (Electron bundles Node.js as fallback)'
            'claude-code: optional pinned Claude Code CLI. NOT required - the app auto-downloads a checksum-verified CLI matching its required version. To force a system binary set CLAUDE_CODE_LOCAL_BINARY=/path/to/claude (npm i -g @anthropic-ai/claude-code)'
            'virtiofsd: Cowork agent workspace VM - shares $HOME into the guest'
            'imagemagick: Computer Use screenshot crop via convert - ONLY for the residual KDE-without-kwin-bridge spectacle tier (bundled bridges cover X11/wlroots/GNOME/KDE 6.6+)'
            'ydotool: Computer Use input on exotic Wayland compositors ONLY (non-wlroots, non-GNOME, non-KDE; requires ydotoold daemon, v1.0+) - wlroots/GNOME/KDE use the bundled bridges'
            'bubblewrap: Claude Code shell sandbox (needed with socat when an organization sandbox policy applies)'
            'socat: Claude Code shell sandbox (with bubblewrap); also a faster Quick Entry toggle via socket (~2ms vs ~25ms python3)'
            'openssh: Claude Code SSH sessions over the system ssh client (without it the built-in SSH engine is used)'
            'bluez: Hardware Buddy (Nibblet BLE pet) - the daemon Web Bluetooth talks to; without it the in-app device scan finds nothing'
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
# The pre-patched tarball ships the official Claude Desktop tree VERBATIM under
# claude-desktop/ (Electron runtime + resources/app.asar already patched + our CU
# bridges under resources/), plus launcher/, icons/, and copyright. No separate
# Electron zip source.
# The release tag is v<pkgver> for the first release of a version and
# v<pkgver>-<_upstreamrel> for a re-release; the tarball name always has the number.
_tag="v${pkgver}"
[[ $_upstreamrel == 1 ]] || _tag+="-${_upstreamrel}"
source_x86_64=("${url}/releases/download/${_tag}/claude-desktop-${pkgver}-${_upstreamrel}-linux.tar.gz")
sha256sums_x86_64=('8929cfefd80c3da65cbd1bd769131cdfba0e6c321cba8fb52d9be8a08fd02e2e')
source_aarch64=("${url}/releases/download/${_tag}/claude-desktop-${pkgver}-${_upstreamrel}-linux-aarch64.tar.gz")
sha256sums_aarch64=('d68afde9e16f13916ceba61410533e4a8615f1f0c473a90090d65f656ca8aeea')
options=('!strip' '!emptydirs')

package() {
    cd "$srcdir"

    # Install the official Claude Desktop tree VERBATIM (from the tarball's
    # claude-desktop/ dir): the Electron runtime (binary, chrome-sandbox, .so
    # files, paks, Chromium locales, snapshots), resources/ with our patched
    # app.asar + app.asar.unpacked + upstream app resources (ion-dist.asar, virtiofsd,
    # cowork-linux-helper; locale JSONs live inside app.asar) + our CU bridges. The tree is verbatim
    # except: the Electron entrypoint is ALREADY renamed to "claude", app.asar is
    # our patched build, and the CU bridges are added. Electron auto-loads the
    # exe-adjacent resources/app.asar (OnlyLoadAppFromAsar fuse), so no resources/
    # remapping is needed and the binary rename is done in the tarball.
    # Install dir is deliberately NOT $pkgname: /usr/lib/claude-desktop matches
    # the .deb/.rpm layout, so the launcher and AppArmor profile are identical
    # across all packaging formats.
    install -dm755 "$pkgdir/usr/lib/claude-desktop"
    cp -r claude-desktop/* "$pkgdir/usr/lib/claude-desktop/"

    # Set SUID on chrome-sandbox (required by Chromium's sandbox). The .install
    # hook re-asserts root ownership + 4755 at install time (cp loses it here).
    if [ -f "$pkgdir/usr/lib/claude-desktop/chrome-sandbox" ]; then
        chmod 4755 "$pkgdir/usr/lib/claude-desktop/chrome-sandbox"
    fi

    # Release stamp for the in-app update check: the release tag this package
    # was built from (v<pkgver>, or v<pkgver>-<_upstreamrel> for a re-release, the
    # tag scheme of our GitHub releases) and the package format, which picks the
    # README install section the "Update available" button opens. It sits in the
    # exe-adjacent resources/, next to app.asar (process.resourcesPath).
    if [[ ! $pkgver =~ ^[0-9]+\.[0-9]+\.[0-9]+$ || ! $_upstreamrel =~ ^[1-9][0-9]*$ ]]; then
        echo "ERROR: pkgver '$pkgver' / _upstreamrel '$_upstreamrel' not in X.Y.Z / N form - cannot write the release stamp" >&2
        return 1
    fi
    printf '{"tag":"%s","format":"pacman"}\n' "$_tag" \
        > "$pkgdir/usr/lib/claude-desktop/resources/cdb-release.json"
    chmod 644 "$pkgdir/usr/lib/claude-desktop/resources/cdb-release.json"

    # Install launcher script (Wayland/X11 detection, env setup, lock cleanup)
    install -Dm755 "$srcdir/launcher/claude-desktop" "$pkgdir/usr/bin/claude-desktop"

    # Install desktop entry.
    # Filename is "com.anthropic.Claude.desktop" to match the live window app_id
    # "com.anthropic.Claude" (Chromium's GetXdgAppId() reads the app's desktopName
    # "com.anthropic.Claude.desktop" from app.asar package.json, strips ".desktop").
    # We now ride upstream's official "com.anthropic.Claude" app identity rather
    # than pinning our own "claude-desktop". On native Wayland there is no
    # WM_CLASS, so KWin/GNOME match by app_id; if the .desktop basename doesn't
    # equal the app_id the dock icon is generic and Alt+Tab shows a duplicate
    # (issue #148). StartupWMClass=com.anthropic.Claude fixes the X11/XWayland
    # path. Content mirrors the official Claude Desktop .deb.
    install -dm755 "$pkgdir/usr/share/applications"
    cat > "$pkgdir/usr/share/applications/com.anthropic.Claude.desktop" << 'EOF'
[Desktop Entry]
Name=Claude
Comment=Desktop application for Claude.ai
GenericName=AI Assistant
Keywords=AI;Chat;Assistant;Code;LLM;
Exec=claude-desktop %U
Icon=claude-desktop
Type=Application
StartupNotify=true
StartupWMClass=com.anthropic.Claude
# second-instance just focuses mainWindow; suppress GNOME's default "New Window" item
SingleMainWindow=true
Categories=Utility;Development;
MimeType=x-scheme-handler/claude;application/vnd.anthropic.mcpb;application/vnd.anthropic.skill;
Actions=NewChat;NewCode;

[Desktop Action NewChat]
Name=New chat
Exec=claude-desktop claude://claude.ai/new

[Desktop Action NewCode]
Name=New Claude Code session
Exec=claude-desktop claude://code/new
EOF

    # Install every icon size the tarball carries (mirrors the official .deb's
    # usr/share/icons/hicolor/ tree).
    if [ -d "$srcdir/icons/hicolor" ]; then
        while IFS= read -r icon; do
            install -Dm644 "$icon" \
                "$pkgdir/usr/share/icons/hicolor/${icon#"$srcdir"/icons/hicolor/}"
        done < <(find "$srcdir/icons/hicolor" -type f -name 'claude-desktop.png' | sort)
    fi

    # GNOME Shell search provider. Upstream's postinst copies these two files out
    # of resources/gnome-search-provider/ at configure time; we ship the same
    # bytes as package files. The .service Exec runs /usr/bin/gjs on
    # searchProvider.js under /usr/lib/claude-desktop, which is our prefix too.
    local _sp="$pkgdir/usr/lib/claude-desktop/resources/gnome-search-provider"
    local _f
    for _f in com.anthropic.Claude.search-provider.ini com.anthropic.Claude.SearchProvider.service searchProvider.js; do
        if [ ! -f "$_sp/$_f" ]; then
            echo "ERROR: resources/gnome-search-provider/$_f missing - upstream layout changed; re-audit" >&2
            return 1
        fi
    done
    if ! grep -qx 'Exec=/usr/bin/gjs -m /usr/lib/claude-desktop/resources/gnome-search-provider/searchProvider.js' \
            "$_sp/com.anthropic.Claude.SearchProvider.service"; then
        echo "ERROR: search provider .service Exec line changed upstream - re-audit" >&2
        return 1
    fi
    install -pDm644 "$_sp/com.anthropic.Claude.search-provider.ini" \
        "$pkgdir/usr/share/gnome-shell/search-providers/com.anthropic.Claude.search-provider.ini"
    install -pDm644 "$_sp/com.anthropic.Claude.SearchProvider.service" \
        "$pkgdir/usr/share/dbus-1/services/com.anthropic.Claude.SearchProvider.service"

    # Shared MIME types (.mcpb/.dxt extensions, .skill). Upstream's postinst
    # copies this file at configure time; we ship it as a package file, and
    # shared-mime-info's 30-update-mime-database hook (pulled in by gtk3)
    # rebuilds the database on install, upgrade and removal.
    local _mime="$pkgdir/usr/lib/claude-desktop/resources/linux-mime/com.anthropic.Claude.xml"
    if [ ! -f "$_mime" ]; then
        echo "ERROR: resources/linux-mime/com.anthropic.Claude.xml missing - upstream layout changed; re-audit" >&2
        return 1
    fi
    install -pDm644 "$_mime" "$pkgdir/usr/share/mime/packages/com.anthropic.Claude.xml"

    # Opt-in TPM access (cloud Cowork / Dispatch Computer Use) and KVM access
    # (local Cowork VM): the rules, the vhost_vsock modules-load file and their
    # root helpers stay disabled inside the tree; the helpers' polkit actions are
    # package files so pkexec shows our prompts. The .install hook does not touch them.
    local _udev="$pkgdir/usr/lib/claude-desktop/resources/linux-udev"
    local _policy=io.github.patrickjaja.claude-desktop-extra.tpm-access.policy
    local _kvm_policy=io.github.patrickjaja.claude-desktop-extra.kvm-access.policy
    for _f in 70-claude-desktop-extra-tpm.rules cdb-tpm-access "$_policy" \
            70-claude-desktop-extra-kvm.rules claude-desktop-extra-vsock.conf cdb-kvm-access "$_kvm_policy"; do
        if [ ! -f "$_udev/$_f" ]; then
            echo "ERROR: resources/linux-udev/$_f missing from the tarball - rebuild it" >&2
            return 1
        fi
    done
    chmod 755 "$_udev" "$_udev/cdb-tpm-access" "$_udev/cdb-kvm-access"
    chmod 644 "$_udev/70-claude-desktop-extra-tpm.rules" "$_udev/$_policy" \
        "$_udev/70-claude-desktop-extra-kvm.rules" "$_udev/claude-desktop-extra-vsock.conf" "$_udev/$_kvm_policy"
    install -pDm644 "$_udev/$_policy" "$pkgdir/usr/share/polkit-1/actions/$_policy"
    install -pDm644 "$_udev/$_kvm_policy" "$pkgdir/usr/share/polkit-1/actions/$_kvm_policy"

    # Upstream license notice (the official .deb's usr/share/doc copyright file,
    # placed at the tarball root by scripts/build-patched-tarball.sh).
    install -Dm644 "$srcdir/copyright" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# vim: set ts=4 sw=4 et:
