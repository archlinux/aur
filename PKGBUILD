# Maintainer: Iswad <iswad@archlinux.org>
# Contributor: Iswad

pkgname=touchdesigner-linux
pkgver=1.10.9
pkgrel=1
pkgdesc="Run TouchDesigner on Linux"
arch=('x86_64')
url="https://github.com/ismail-bahloul/TouchDesigner-Linux"
license=('custom:custom')
_td_ver=2025.33550

depends=(
    'python' 'git' 'curl' 'wget' 'tar' 'xz'
    'cabextract' 'unzip' 'p7zip' 'innoextract'
    'mesa-utils' 'vulkan-tools' 'vulkan-icd-loader'
    'lib32-vulkan-icd-loader' 'lib32-glib2' 'lib32-gcc-libs'
    'lib32-libx11' 'lib32-libxext' 'lib32-libxrender'
    'lib32-libxrandr' 'lib32-libxi' 'lib32-libxcursor'
    'lib32-libxfixes' 'lib32-libxinerama' 'lib32-libxxf86vm'
    'lib32-libxcomposite' 'lib32-gnutls' 'lib32-freetype2'
    'lib32-fontconfig' 'lib32-alsa-lib' 'lib32-libunwind'
    'libunwind' 'xorg-xwayland'
)
makedepends=()
optdepends=('nvidia-utils: NVIDIA GPU acceleration')
install="${pkgname}.install"
options=('!strip')
provides=("${pkgname}-${pkgver}")
conflicts=()
replaces=()

_repo_url="https://github.com/ismail-bahloul/TouchDesigner-Linux/archive/refs/tags/v${pkgver}.tar.gz"
_soda_version="9.0-1"
_soda_url="https://github.com/bottlesdevs/wine/releases/download/soda-${_soda_version}/soda-${_soda_version}-x86_64.tar.xz"
_td_url="https://download.derivative.ca/TouchDesigner.${_td_ver}.exe"
_dxvk_version="2.7.1"
_dxvk_url="https://github.com/doitsujin/dxvk/releases/download/v${_dxvk_version}/dxvk-${_dxvk_version}.tar.gz"
_winetricks_url="https://raw.githubusercontent.com/Winetricks/winetricks/master/src/winetricks"

source=(
    "${pkgname}-${pkgver}.tar.gz::${_repo_url}"
    "soda-${_soda_version}.tar.xz::${_soda_url}"
    "TouchDesigner.${_td_ver}.exe::${_td_url}"
    "dxvk-${_dxvk_version}.tar.gz::${_dxvk_url}"
    "winetricks::${_winetricks_url}"
    "touchdesigner-launcher.py"
    "touchdesigner-linux.install"
)
sha256sums=('SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP')

# TouchDesigner's installer is a 7z archive wrapping an Inno Setup executable up
# to 2025.33230, which innoextract can unpack. From 2025.33500 on it is a single
# Inno Setup 7 executable: stock innoextract 1.9 fails with "Unexpected setup
# loader revision: 2" and the crazy-max fork with "cannot change slices in
# single-file setup". Detect the format and run those installers silently in
# Wine instead (this is what `td-install` does too).
_install_touchdesigner() {
    local exe="${srcdir}/TouchDesigner.${_td_ver}.exe" inner tmp

    # The outer file is the first "Path =" line of the listing; a second,
    # plain-name .exe entry (setup.exe) means the old 7z-wrapped format.
    inner=$(7z l -slt "$exe" \
        | awk '/^Path = /{ print substr($0, 8) }' \
        | tail -n +2 \
        | grep -E '^[^/]+\.exe$' \
        | head -n1 || true)

    if [ -n "$inner" ]; then
        msg2 "Unpacking the Inno Setup installer (7z + innoextract)..."
        tmp=$(mktemp -d "${srcdir}/td-inno.XXXXXX")
        if 7z x -y -o"${tmp}/7z" "$exe" >/dev/null 2>&1 \
            && innoextract -d "${tmp}/inno" "${tmp}/7z/${inner}" >/dev/null 2>&1 \
            && [ -d "${tmp}/inno/\$/app" ]; then
            mkdir -p td
            cp -r "${tmp}/inno/\$/app/." td/ >/dev/null 2>&1
            if [ -d "${tmp}/inno/commonappdata" ]; then
                mkdir -p td-commonappdata
                cp -r "${tmp}/inno/commonappdata/." td-commonappdata/ >/dev/null 2>&1
            fi
            rm -rf "$tmp"
            return 0
        fi
        rm -rf "$tmp"
        msg2 "innoextract could not unpack this installer; running it in Wine..."
    fi

    # Inno Setup 7 silent install into the prepared prefix, then move the files
    # out of it: the packaged default prefix must not ship a second copy of
    # TouchDesigner.
    WINEDLLOVERRIDES="mscoree=;winemenubuilder.exe=d" \
        wine64 "$exe" /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP- \
        "/DIR=C:\\Program Files\\TouchDesigner" >/dev/null 2>&1 || true
    if [ ! -f "${WINEPREFIX}/drive_c/Program Files/TouchDesigner/bin/TouchDesigner.exe" ]; then
        error "The TouchDesigner installer did not complete."
        return 1
    fi
    mkdir -p td
    cp -r "${WINEPREFIX}/drive_c/Program Files/TouchDesigner/." td/ >/dev/null 2>&1
    rm -rf "${WINEPREFIX}/drive_c/Program Files/TouchDesigner"
}

build() {
    msg2 "Extracting Soda Wine..."
    mkdir -p soda-wine && tar -xJf "soda-${_soda_version}.tar.xz" -C soda-wine --strip-components=1 >/dev/null 2>&1
    msg2 "Extracting DXVK..."
    mkdir -p dxvk && tar -xzf "dxvk-${_dxvk_version}.tar.gz" -C dxvk --strip-components=1 >/dev/null 2>&1
    chmod +x winetricks

    msg2 "Setting up Wine prefix..."
    export WINEPREFIX="${srcdir}/prefix-template" WINEDLLOVERRIDES="mscoree="
    export PATH="${srcdir}/soda-wine/bin:${PATH}"
    mkdir -p "${WINEPREFIX}"
    # Keep the log: when Wine cannot start (missing libunwind, no display...)
    # the real reason is in here, not in the later "installer did not
    # complete" message.
    wine64 wineboot -u >"${srcdir}/wineboot.log" 2>&1 || true
    if [ ! -d "${WINEPREFIX}/drive_c/windows/system32" ]; then
        error "Wine could not initialise its prefix."
        tail -n 20 "${srcdir}/wineboot.log" >&2 2>/dev/null || true
        return 1
    fi
    "${srcdir}/dxvk/setup_dxvk.sh" install >/dev/null 2>&1 || true
    "${srcdir}/winetricks" -q corefonts >/dev/null 2>&1 || true
    msg2 "Wine prefix ready."

    msg2 "Extracting TouchDesigner..."
    _install_touchdesigner

    msg2 "Installing Lucida Console mono font..."
    LUCIDA_SRC="${srcdir}/TouchDesigner-Linux-${pkgver}/Assets/lucon.ttf"
    if [ -f "$LUCIDA_SRC" ] && [ -d "${WINEPREFIX}/drive_c/windows/Fonts" ]; then
        cp "$LUCIDA_SRC" "${WINEPREFIX}/drive_c/windows/Fonts/lucon.ttf"
        wineserver -k >/dev/null 2>&1 || true
        wine64 reg add \
            "HKLM\\Software\\Microsoft\\Windows NT\\CurrentVersion\\Fonts" \
            /v "Lucida Console (TrueType)" /d "lucon.ttf" /f >/dev/null 2>&1 || true
        wineserver -k >/dev/null 2>&1 || true
        msg2 "Lucida Console mono font installed."
    else
        msg2 "lucon.ttf not found in source; skipping Lucida Console install."
    fi

    msg2 "Copying ProgramData into prefix template..."
    if [ -d "td-commonappdata" ]; then
        mkdir -p "${WINEPREFIX}/drive_c/ProgramData"
        cp -r td-commonappdata/* "${WINEPREFIX}/drive_c/ProgramData/" >/dev/null 2>&1
    fi

    msg2 "Patching all .toe files in prefix template + TD samples..."
    TOE_EXP="$(find "${srcdir}/td" -type f -iname 'toeexpand.exe' -print -quit 2>/dev/null)"
    TOE_COL="$(find "${srcdir}/td" -type f -iname 'toecollapse.exe' -print -quit 2>/dev/null)"
    FIX_FILE="TouchDesigner-Linux-${pkgver}/Assets/wine_ui_fixes.tox"
    if [ -n "$TOE_EXP" ] && [ -n "$TOE_COL" ] && [ -f "$FIX_FILE" ]; then
        # Extract fix entries first
        FIX_TMP=$(mktemp -d /tmp/td_build_fix.XXXXXX)
        cp "$FIX_FILE" "$FIX_TMP/fix.tox"
        WINEPREFIX="$WINEPREFIX" wine64 "$TOE_EXP" "z:${FIX_TMP}/fix.tox" >/dev/null 2>&1 || true
        FIX_ENTS=()
        if [ -f "$FIX_TMP/fix.tox.toc" ]; then
            while IFS= read -r entry; do
                [ -z "$entry" ] && continue
                [[ "$entry" == \#* ]] && continue
                [ "$entry" = ".build" ] && continue
                FIX_ENTS+=("$entry")
            done < "$FIX_TMP/fix.tox.toc"
        fi

        # Patch all .toe files in TD samples and prefix template
        for toe_root in "${WINEPREFIX}/drive_c/ProgramData" "${srcdir}/td"; do
            [ ! -d "$toe_root" ] && continue
            find "$toe_root" -type f -iname '*.toe' -print0 2>/dev/null | while IFS= read -r -d '' toe; do
                B=$(basename "$toe") D=$(dirname "$toe")
                DIR="$D/${B}.dir" TOC="$D/${B}.toc" W="z:${toe}"
                rm -rf "$DIR" "$TOC"
                WINEPREFIX="$WINEPREFIX" wine64 "$TOE_EXP" "$W" >/dev/null 2>&1 || true
                NEEDS=false; [ ! -d "$DIR/wine_ui_fixes" ] && NEEDS=true
                rm -rf "$DIR" "$TOC"
                $NEEDS || continue
                WINEPREFIX="$WINEPREFIX" wine64 "$TOE_EXP" "$W" >/dev/null 2>&1 || true
                [ -d "$DIR" ] || continue
                MTMP=$(mktemp -d /tmp/td_build_merge.XXXXXX)
                cp "$FIX_FILE" "$MTMP/fix.tox"
                WINEPREFIX="$WINEPREFIX" wine64 "$TOE_EXP" "z:${MTMP}/fix.tox" >/dev/null 2>&1 || true
                [ -d "$MTMP/fix.tox.dir" ] && cp -rf "$MTMP/fix.tox.dir/"* "$DIR/" 2>/dev/null
                rm -rf "$MTMP"
                for entry in "${FIX_ENTS[@]}"; do echo "$entry" >> "$TOC"; done 2>/dev/null
                WINEPREFIX="$WINEPREFIX" wine64 "$TOE_COL" "$W" >/dev/null 2>&1 || true
                rm -rf "$DIR" "$TOC"
            done
        done
        rm -rf "$FIX_TMP"
    fi
}

package() {
    local RD="${srcdir}/TouchDesigner-Linux-${pkgver}" P="/opt/touchdesigner"

    # ── Install Wine runner ──
    msg2 "Installing Soda Wine..."
    mkdir -p "${pkgdir}${P}/wine"
    cp -r "${srcdir}/soda-wine/"* "${pkgdir}${P}/wine/" >/dev/null 2>&1

    # ── Install TouchDesigner ──
    msg2 "Installing TouchDesigner..."
    mkdir -p "${pkgdir}${P}/td"
    if [ -d "${srcdir}/td/app" ]; then
        cp -r "${srcdir}/td/app/"* "${pkgdir}${P}/td/" >/dev/null 2>&1
    else
        cp -r "${srcdir}/td/"* "${pkgdir}${P}/td/" >/dev/null 2>&1
    fi
    if [ -d "${srcdir}/td-commonappdata" ]; then
        mkdir -p "${pkgdir}${P}/data/ProgramData"
        cp -r "${srcdir}/td-commonappdata/"* "${pkgdir}${P}/data/ProgramData/" >/dev/null 2>&1
    fi

    # ── Install DXVK ──
    msg2 "Installing DXVK..."
    mkdir -p "${pkgdir}${P}/dxvk"
    cp -r "${srcdir}/dxvk/"* "${pkgdir}${P}/dxvk/" >/dev/null 2>&1

    # ── Install winetricks ──
    install -Dm755 "${srcdir}/winetricks" "${pkgdir}${P}/winetricks"

    # ── Pre-made Wine prefix ──
    msg2 "Packaging pre-made Wine prefix..."
    mkdir -p "${pkgdir}${P}/default-prefix"
    cp -r "${srcdir}/prefix-template/"* "${pkgdir}${P}/default-prefix/" >/dev/null 2>&1

    # ── Font fix ──
    if [ -f "${RD}/Assets/wine_ui_fixes.tox" ]; then
        install -Dm644 "${RD}/Assets/wine_ui_fixes.tox" "${pkgdir}${P}/wine_ui_fixes.tox"
    fi

    # ── Lucida Console mono font (fixes upgrades of existing user prefixes) ──
    if [ -f "${RD}/Assets/lucon.ttf" ]; then
        install -Dm644 "${RD}/Assets/lucon.ttf" "${pkgdir}${P}/lucon.ttf"
    fi

    # ── Backups dir ──
    mkdir -p "${pkgdir}${P}/backups" && chmod 777 "${pkgdir}${P}/backups"

    # ── Version file ──
    {
        echo "TouchDesigner ${_td_ver}"
        echo "Soda Wine ${_soda_version}"
        echo "DXVK ${_dxvk_version}"
    } > "${pkgdir}${P}/VERSION"

    # ── Launcher Python script ──
    msg2 "Installing launcher..."
    install -Dm755 "${srcdir}/touchdesigner-launcher.py" "${pkgdir}${P}/app/touchdesigner-launcher.py"
    mkdir -p "${pkgdir}/usr/bin"
    ln -sf "${P}/app/touchdesigner-launcher.py" "${pkgdir}/usr/bin/touchdesigner"

    # ── td-install ──
    if [ -f "${RD}/td-install" ]; then
        install -Dm755 "${RD}/td-install" "${pkgdir}/usr/bin/td-install"
        mkdir -p "${pkgdir}/usr/share/touchdesigner-linux"
        cp -r "${RD}/td_lib" "${pkgdir}/usr/share/touchdesigner-linux/" >/dev/null 2>&1
        cp -f "${P}/wine_ui_fixes.tox" "${pkgdir}/usr/share/touchdesigner-linux/wine_ui_fixes.tox" 2>/dev/null || true
    fi

    # ── Desktop entry ──
    msg2 "Creating desktop entry..."
    mkdir -p "${pkgdir}/usr/share/applications"
    cat > "${pkgdir}/usr/share/applications/touchdesigner.desktop" << DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=TouchDesigner ${_td_ver}
Comment=Real-time visual development platform
Exec=${P}/app/touchdesigner-launcher.py
Icon=touchdesigner
Terminal=false
Categories=Development;Graphics;
StartupNotify=true
DESKTOP

    # ── File handler desktop entry (for double-click on .toe) ──
    cat > "${pkgdir}/usr/share/applications/touchdesigner-file.desktop" << HANDLER
[Desktop Entry]
Version=1.0
Type=Application
Name=TouchDesigner
Comment=Open .toe project
Exec=${P}/app/touchdesigner-launcher.py %u
Icon=touchdesigner
NoDisplay=true
MimeType=application/x-touchdesigner-toe;application/x-touchdesigner-tox;
StartupNotify=true
Categories=Graphics;
HANDLER

    # ── MIME types ──
    msg2 "Installing MIME types..."
    mkdir -p "${pkgdir}/usr/share/mime/packages"
    cat > "${pkgdir}/usr/share/mime/packages/touchdesigner.xml" << MIME
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
    <mime-type type="application/x-touchdesigner-toe">
        <comment>TouchDesigner project file</comment>
        <glob pattern="*.toe" priority="100"/>
        <icon name="touchdesigner-toe"/>
    </mime-type>
    <mime-type type="application/x-touchdesigner-tox">
        <comment>TouchDesigner component file</comment>
        <glob pattern="*.tox" priority="100"/>
        <icon name="touchdesigner-tox"/>
    </mime-type>
</mime-info>
MIME

    # ── Icons ──
    msg2 "Installing icons..."
    if [ -d "${RD}/Assets/Icons" ]; then
        # App icon in apps/ (used by .desktop files)
        install -Dm644 "${RD}/Assets/Icons/TouchDesigner.svg" \
            "${pkgdir}/usr/share/icons/hicolor/scalable/apps/touchdesigner.svg"

        # MIME icons in mimetypes/ (freedesktop spec)
        install -Dm644 "${RD}/Assets/Icons/TouchDesigner-toe.svg" \
            "${pkgdir}/usr/share/icons/hicolor/scalable/mimetypes/touchdesigner-toe.svg"
        install -Dm644 "${RD}/Assets/Icons/TouchDesigner-tox.svg" \
            "${pkgdir}/usr/share/icons/hicolor/scalable/mimetypes/touchdesigner-tox.svg"

        # Also copy to apps/ as fallback
        install -Dm644 "${RD}/Assets/Icons/TouchDesigner-toe.svg" \
            "${pkgdir}/usr/share/icons/hicolor/scalable/apps/touchdesigner-toe.svg"
        install -Dm644 "${RD}/Assets/Icons/TouchDesigner-tox.svg" \
            "${pkgdir}/usr/share/icons/hicolor/scalable/apps/touchdesigner-tox.svg"
    fi

    # ── Default file associations via post-install hook (.install) ──
    msg2 "File associations will be set on install via xdg-mime"
}
