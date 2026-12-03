pkgname=bitchord-desktop-bin
pkgver=1.10.2rc2
pkgrel=1
pkgdesc="Aesthetic YouTube Music desktop player with lossless audio, lyrics, and spectrum inspector"
arch=('x86_64')
url="https://github.com/efzynx/BitChord-Desktop"
license=('GPL-3.0-or-later')
depends=(
    'alsa-lib'
    'freetype2'
    'gtk3'
    'hicolor-icon-theme'
    'libglvnd'
    'libx11'
    'libxext'
    'libxi'
    'libxrender'
    'libxtst'
    'xdg-utils'
    'zlib'
)
provides=('bitchord')
conflicts=('bitchord')
options=('!strip')
source_x86_64=(
    "BitChord-1.10.2-rc.2-linux-x64.tar.gz::https://github.com/efzynx/BitChord-Desktop/releases/download/v1.10.2-rc.2/BitChord-1.10.2-rc.2-linux-x64.tar.gz"
    "bitchord.desktop"
    "bitchord.png"
)
sha256sums_x86_64=(
    '4947f31a2b1354c97b06b9942aad3e032b7785220d623548afa63246a0648d42'
    '49260a7602c56d6eed99819fcc69409b66c7cd30065bab552659c1fe89ba9fb6'
    '9b158be1d5a6f9350a922e8fe7a1ddccf870f36605897160cf51b3d184f1c4cf'
)

package() {
    install -dm755 "${pkgdir}/opt/bitchord"
    cp -a "${srcdir}/BitChord/." "${pkgdir}/opt/bitchord/"
    CFG_FILE="${pkgdir}/opt/bitchord/lib/app/BitChord.cfg"
    if [ -f "$CFG_FILE" ]; then
        grep -Ev '^java-options=(-Xms|-Xmx|-XX:\+UseG1GC|-XX:\+UseStringDeduplication|-XX:G1PeriodicGC|-XX:MaxGCPauseMillis|-XX:SoftRefLRUPolicyMSPerMB|-Xshare:)' "$CFG_FILE" > "${CFG_FILE}.tmp"
        mv "${CFG_FILE}.tmp" "$CFG_FILE"
    fi

    chmod 755 "${pkgdir}/opt/bitchord/bin/BitChord"
    if [ -f "${pkgdir}/opt/bitchord/bin/party-server" ]; then
        chmod 755 "${pkgdir}/opt/bitchord/bin/party-server"
    fi
    find "${pkgdir}/opt/bitchord" -type f -name "*.so*" -exec chmod 755 {} +
    if [ -d "${pkgdir}/opt/bitchord/lib/runtime" ]; then
        find "${pkgdir}/opt/bitchord/lib/runtime" -type f \( -path "*/bin/*" -o -name "jspawnhelper" -o -name "*.so*" \) -exec chmod 755 {} +
    fi

    install -dm755 "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/bitchord" <<'WRAPPER'
#!/bin/sh
PROFILE_FILE="${XDG_DATA_HOME:-$HOME/.local/share}/bitchord/jvm-profile.flags"
DEFAULT_JVM_FLAGS="-Xms64m -Xmx768m -XX:+UseG1GC -XX:MaxGCPauseMillis=25 -Xshare:auto"
JVM_PROFILE_FLAGS="$DEFAULT_JVM_FLAGS"
if [ -f "$PROFILE_FILE" ]; then
    CUSTOM_FLAGS="$(cat "$PROFILE_FILE" 2>/dev/null || true)"
    if [ -n "$CUSTOM_FLAGS" ]; then
        JVM_PROFILE_FLAGS="$CUSTOM_FLAGS"
    fi
fi
export JAVA_TOOL_OPTIONS="$JVM_PROFILE_FLAGS ${JAVA_TOOL_OPTIONS:-}"
if [ -n "${WAYLAND_DISPLAY:-}" ] || [ "${XDG_SESSION_TYPE:-}" = "wayland" ]; then
    export _JAVA_AWT_WM_NONREPARENTING="${_JAVA_AWT_WM_NONREPARENTING:-1}"
fi
exec /opt/bitchord/bin/BitChord "$@"
WRAPPER
    chmod 755 "${pkgdir}/usr/bin/bitchord"

    install -Dm644 "${srcdir}/bitchord.desktop" "${pkgdir}/usr/share/applications/bitchord.desktop"
    install -Dm644 "${srcdir}/bitchord.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/bitchord.png"
}
