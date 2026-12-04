# Maintainer: Jürg Rechsteiner <info@computer-experte.ch>
pkgname=verlauf-leeren
pkgver=2.0.1
pkgrel=2
pkgdesc="Selektives Löschen von KDE-/GTK-Verlaufs- und Cache-Daten (GUI und CLI)"
arch=('any')
url="https://github.com/wergosam/verlauf-leeren"
license=('GPL-3.0-or-later')
depends=('python' 'python-pyqt6')
optdepends=('libnotify: Desktop-Benachrichtigungen (--notify)'
            'qt6-tools: qdbus6 für Klipper und Abmelden')
makedepends=('git')
# Der Tag v${pkgver} muss im Repository existieren (git tag v2.0.0 && git push --tags)
source=("${pkgname}::git+${url}.git#tag=v${pkgver}")
sha256sums=('50e7d21082fd5cef71a65fe446bc590d3dd25cfdd05ca7365da15ca15f1df20d')

check() {
    cd "${pkgname}"
    # Die Tests brauchen kein echtes Qt (die GUI wird mit einem Stub geprüft)
    python -m unittest discover -s tests -t .
}

package() {
    cd "${pkgname}"

    # 1. Programm (Paket + Starter)
    install -d "${pkgdir}/usr/share/${pkgname}"
    cp -r verlauf_leeren "${pkgdir}/usr/share/${pkgname}/"
    find "${pkgdir}/usr/share/${pkgname}" -name __pycache__ -type d -prune -exec rm -rf {} +
    install -Dm755 verlauf-leeren.py "${pkgdir}/usr/share/${pkgname}/verlauf-leeren.py"

    # 2. Ausführbarer Starter in /usr/bin
    install -d "${pkgdir}/usr/bin"
    printf '%s\n' '#!/bin/sh' \
        'exec python3 /usr/share/verlauf-leeren/verlauf-leeren.py "$@"' \
        > "${pkgdir}/usr/bin/${pkgname}"
    chmod 755 "${pkgdir}/usr/bin/${pkgname}"

    # 3. Icons: alle Größen ins hicolor-Theme (+ Fallback in pixmaps)
    for f in icons/hicolor/*/apps/${pkgname}.png; do
        size="$(basename "$(dirname "$(dirname "$f")")")"
        install -Dm644 "$f" "${pkgdir}/usr/share/icons/hicolor/${size}/apps/${pkgname}.png"
    done
    install -Dm644 "${pkgname}.png" "${pkgdir}/usr/share/pixmaps/${pkgname}.png"

    # 4. Starter im Anwendungsmenü
    install -Dm644 "${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"

    # 5. Lizenz und Dokumentation
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 README.de.md "${pkgdir}/usr/share/doc/${pkgname}/README.de.md"
}
