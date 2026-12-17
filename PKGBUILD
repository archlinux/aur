# Maintainer: steven (yakuda) <yakuda@outlook.de>
# DC Yakuda_nya_owo
# PKGBUILD fuer yakuda-connect — VR-Launcher fuer WiVRn/WayVR (Arch Linux)
#
# Installieren (zieht alle Abhaengigkeiten automatisch):  yay -S yakuda-connect
#
# Haengt an einem GitHub-Tag, nicht am main-Branch.
#
# ACHTUNG: Diese Datei ist nur die KOPIE fuers Projekt.
# Das echte AUR-Paket liegt in ~/yakuda-connect (eigenes Git-Repo).
# Von dort wird gepusht — nicht von hier.

pkgname=yakuda-connect
pkgver=1.5.9
pkgrel=1
pkgdesc="WiVRn VR management software with gaming optimization and OpenXR/OpenVR fixes"
arch=('any')
url="https://github.com/yakuda-stack/yakuda-connect"
license=('GPL-3.0-or-later')
# Pflicht-Abhaengigkeiten -> werden automatisch mitinstalliert:
depends=('python' 'pyside6' 'python-setproctitle')
# Optionale Laufzeit-Werkzeuge (das Tool ruft sie auf, falls vorhanden):
optdepends=('iproute2: Headset-Verbindungserkennung (ss)'
            'libpulse: Headset-Verbindungserkennung (pactl)'
            'polkit: Wiederherstellen von System-VR-Dateien (pkexec)'
            'git: Herunterladen des WayVR-Overlay-Designs'
            'curl: Alternative zum Design-Download (falls kein git)'
            'playerctl: Media-Tasten in der WayVR-Watch'
            'yay: Installation der Tools ueber den AUR'
            'flatpak: Installation einzelner Tools (ProtonPlus, Unity Hub) ueber Flathub'
            'fuse2: AppImage-Tools mit klassischem Runtime (aeltere AppImages)'
            'fuse3: AppImage-Tools mit neuem type2-Runtime (Standard)'
            'libcap: VR-Prioritaet setzen (setcap/getcap)'
            'wivrn-server: VR-Streaming-Server (Kernfunktion)'
            'wivrn-dashboard: Konfigurationsoberflaeche fuer WiVRn'
            'opencomposite-git: OpenVR-Kompatibilitaet fuer VRChat & Co.'
            'cmake: xrBinder bauen (OpenXR-Tastenbelegung im Controls-Tab)')
provides=('yakuda-connect')
conflicts=('yakuda-connect-git')
# Tag-Format im Repo ist v<version> -> v1.1.2
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# Wird von 'updpkgsums' im AUR-Ordner gesetzt — NICHT von Hand eintragen.
sha256sums=('c6f9baf5b7c6ceebcb65cda682fe1b18a0d439e3f3d9941b57e5f49eccbb1220')

package() {
    cd "$srcdir/$pkgname-$pkgver"
    local dest="$pkgdir/usr/share/yakuda-connect"

    # Programmdateien installieren (nur, was existiert).
    # tests/ und packaging/ gehoeren NICHT ins Paket.
    install -d "$dest"
    # locales/ ist PFLICHT: dort liegen seit v1.1.5 alle Texte der
    # Oberflaeche. Fehlt der Ordner, bricht translations.py beim Start ab.
    # CHANGELOG.md/HIGHLIGHTS.md: seit v1.3.0 in der App lesbar
    # (Einstellungen -> Community & Updates). Fehlen sie, zeigt der Dialog
    # nur einen GitHub-Link.
    for item in core ui assets locales config starter.py CHANGELOG.md HIGHLIGHTS.md; do
        [ -e "$item" ] && cp -r "$item" "$dest/"
    done

    # Aufraeumen: Bytecode und Build-Reste gehoeren nicht ins Paket
    find "$dest" -type d -name '__pycache__' -prune -exec rm -rf {} +
    find "$dest" -type f -name '*.py[co]' -delete
    # Bytecode HIER frisch erzeugen (seit v1.4.4): /usr/share ist fuer den
    # Nutzer schreibgeschuetzt — ohne vorkompilierte .pyc uebersetzt Python
    # bei JEDEM Start alle Module neu (gemessen ~0,2 s). -d setzt den Pfad,
    # der spaeter in Tracebacks steht. Nach einem Python-Update ohne
    # Paket-Neubau werden die .pyc nur ignoriert (wie bisher, kein Fehler).
    python -m compileall -q -d /usr/share/yakuda-connect "$dest" >/dev/null || true
    # Reproduzierbare Rechte (cp -r erbt sonst die Rechte aus dem Checkout)
    find "$dest" -type d -exec chmod 755 {} +
    find "$dest" -type f -exec chmod 644 {} +

    # Startbefehl /usr/bin/yakuda-connect anlegen (Einstiegspunkt: starter.py)
    install -d "$pkgdir/usr/bin"
    cat > "$pkgdir/usr/bin/yakuda-connect" <<'LAUNCH'
#!/bin/sh
cd /usr/share/yakuda-connect || exit 1
exec python starter.py "$@"
LAUNCH
    chmod 755 "$pkgdir/usr/bin/yakuda-connect"

    # Terminal-Modus (ohne Qt, spart RAM): Kurzbefehle YC-* (core/cli.py).
    # Die Markierungszeile erkennt core/cli_install.py wieder.
    local shim cmd
    for shim in YC-help:help YC-status:status YC-wivrn-toggle:wivrn-toggle \
                YC-openvr:openvr YC-encoder:encoder YC-GPU:gpu \
                YC-killapps:killapps YC-autostart-reset:autostart-reset YC-pairing:pairing \
                YC-cleanup:cleanup; do
        cmd="${shim#*:}"
        printf '#!/bin/sh\n# yakuda-connect cli shim\nexec /usr/bin/yakuda-connect --cli %s "$@"\n' \
            "$cmd" > "$pkgdir/usr/bin/${shim%%:*}"
        chmod 755 "$pkgdir/usr/bin/${shim%%:*}"
    done

    # .desktop-Eintrag — WICHTIG: die .download-Variante nutzt 'Exec=yakuda-connect'
    # und 'Icon=yakuda-connect'. Die andere zeigt auf /opt und waere hier kaputt.
    install -Dm644 yakuda-connect.desktop.download \
        "$pkgdir/usr/share/applications/yakuda-connect.desktop"

    # Icon EXPLIZIT benennen (assets/ enthaelt auch Screenshots!)
    install -Dm644 assets/yakuda_icon_512.png \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/yakuda-connect.png"
    if [ -f assets/yakuda_icon.svg ]; then
        install -Dm644 assets/yakuda_icon.svg \
            "$pkgdir/usr/share/icons/hicolor/scalable/apps/yakuda-connect.svg"
    fi

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
