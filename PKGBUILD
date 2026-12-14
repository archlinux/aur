# Maintainer: FredericChopin
#
# JabRef 6 pre-release from the official portable Linux build, installed side
# by side with the Arch package 'jabref' (5.x):
#   /opt/jabref-beta            program incl. bundled Java runtime
#   /usr/bin/jabref-beta        launcher
#   jabref-beta.desktop         menu entry "JabRef 6 (beta)"
#
# Do not open the same .bib file in JabRef 5 and 6 at the same time.
#
# Update to a newer pre-release: change _tag and pkgver, reset pkgrel=1, run
#   updpkgsums && makepkg --printsrcinfo > .SRCINFO

pkgname=jabref-beta-bin
_tag=v6.0-beta.2
pkgver=6.0beta2          # pacman orders 6.0beta2 < 6.0, so a final 6.0 counts as newer
pkgrel=1
pkgdesc="Graphical Java application for managing BibTeX and biblatex (.bib) databases (6.0 pre-release, bundled JRE)"
arch=('x86_64' 'aarch64')
url="https://www.jabref.org"
license=('MIT' 'GPL-2.0-only WITH Classpath-exception-2.0')   # JabRef; bundled OpenJDK runtime
depends=('gtk3' 'libxtst' 'alsa-lib' 'fontconfig' 'hicolor-icon-theme')
optdepends=('python: native messaging host for the JabRef browser extension')
options=('!strip' '!debug')
source=("jabref-beta.desktop"
        "LICENSE-${_tag}::https://raw.githubusercontent.com/JabRef/jabref/${_tag}/LICENSE")
source_x86_64=("JabRef-portable_linux-${_tag}.tar.gz::https://github.com/JabRef/jabref/releases/download/${_tag}/JabRef-portable_linux.tar.gz")
source_aarch64=("JabRef-portable_linux_arm64-${_tag}.tar.gz::https://github.com/JabRef/jabref/releases/download/${_tag}/JabRef-portable_linux_arm64.tar.gz")
sha256sums=('6bb226b6125a02fde707a21931cb2b3c7f895bfabc9b61cddca19d137c0091bd'
            'a5ab0964b6b181662a2728091a97a8c6e9f7eb0165e4d48738741c13f95c889d')
sha256sums_x86_64=('f4bfedeb11564febc278e0796d8e5f6fba80791c26378f68f3b9b0fa6937d852')
sha256sums_aarch64=('5c5541ba2184572d2368f4c0497cbf8fefe91bf221f3081741a3a1e6e9b9d3df')

package() {
  install -dm755 "${pkgdir}/opt/jabref-beta"
  cp -a "${srcdir}/JabRef/." "${pkgdir}/opt/jabref-beta/"

  # launcher
  install -dm755 "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/jabref-beta" <<'EOF'
#!/bin/sh
exec /opt/jabref-beta/bin/JabRef "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/jabref-beta"

  # menu entry and icon
  install -Dm644 "${srcdir}/jabref-beta.desktop" \
    "${pkgdir}/usr/share/applications/jabref-beta.desktop"
  install -Dm644 "${srcdir}/JabRef/lib/JabRef.png" \
    "${pkgdir}/usr/share/icons/hicolor/64x64/apps/jabref-beta.png"

  # licenses: JabRef (MIT) and the bundled Java runtime
  install -Dm644 "${srcdir}/LICENSE-${_tag}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  ln -s /opt/jabref-beta/lib/runtime/legal "${pkgdir}/usr/share/licenses/${pkgname}/java-runtime"
}
