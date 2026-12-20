# Maintainer: MCbabel <https://github.com/MCbabel>
pkgname=steam-manifest-downloader-terminal-bin
_pkgname=steam-manifest-downloader-terminal
pkgver=2.0.2
pkgrel=1
pkgdesc="Terminal UI and headless CLI (smd) of Steam Manifest Downloader (precompiled)"
arch=('x86_64')
url="https://github.com/MCbabel/Steam-Manifest-Downloader"
license=('GPL-2.0-or-later')
depends=('hicolor-icon-theme')
optdepends=('xdg-terminal-exec: open the menu entry on desktops using the XDG terminal launcher')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=(!strip)
source=(
  "smd-${pkgver}::${url}/releases/download/v${pkgver}/Steam-Manifest-Downloader-Terminal_${pkgver}_linux-x64"
  "LICENSE-${pkgver}::${url}/raw/v${pkgver}/LICENSE"
)
sha256sums=('d05049056e5398b0d1015892292fff2f82de86d75e9f27fcbb7ba52923a228df'
            'f9c375a1be4a41f7b70301dd83c91cb89e41567478859b77eef375a52d782505')

package() {
  install -Dm755 "${srcdir}/smd-${pkgver}" "${pkgdir}/usr/bin/smd"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/${_pkgname}.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Steam Manifest Downloader – Terminal
Comment=Open the interactive smd terminal interface
Comment[de]=Die interaktive Terminaloberfläche von smd öffnen
Icon=steam-manifest-downloader-terminal
TryExec=/usr/bin/smd
Exec=/usr/bin/smd tui
Terminal=true
Categories=Utility;ConsoleOnly;
Keywords=Steam;smd;TUI;CLI;Manifest;Download;
EOF
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg" <<'EOF'
<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
  <rect x="4" y="4" width="120" height="120" rx="26" fill="#405fe4"/>
  <rect x="14" y="22" width="100" height="84" rx="12" fill="#121c40"/>
  <path d="M30 46l17 17-17 17M65 85h31" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M80 40v26M67 54l13 13 13-13" fill="none" stroke="#79caff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
EOF
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
