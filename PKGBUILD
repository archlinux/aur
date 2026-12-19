# Maintainer: Jiri Doubravsky (DoubyCz) <douby@douby.cz>
#
# OpenKingdoms - from-scratch open-source engine for Total Annihilation: Kingdoms
# (Cavedog, 1999). This is the prebuilt Linux release from upstream, for those who
# would rather not compile. The engine ships no game content and never will: it
# reads the original .hpi archives, which the user supplies from their own copy
# (GOG Total Annihilation Commander Pack, or the original CDs).
#
# Point the engine at your copy with --game-dir, or export TAK_GAME_DIR.
# The folder is remembered after the first run.
#
# Built from source instead: openkingdoms (latest tag) or openkingdoms-git (HEAD).

pkgname=openkingdoms-bin
pkgver=0.8.2
pkgrel=1
pkgdesc='Open-source engine for Total Annihilation: Kingdoms (1999), prebuilt release. Requires you own the original game.'
arch=('x86_64')
url='https://github.com/OpenKingdoms/OpenKingdoms'
# The engine is GPL; FFmpeg (Bink decoder only) is built into the binary under the
# LGPL, miniz is MIT and miniaudio is MIT-0 (see THIRD-PARTY.txt).
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later' 'MIT' 'MIT-0')
# Upstream links FFmpeg statically, so ffmpeg is not a dependency. SDL2 comes in
# the archive as a library beside the binary; the system one is used instead.
# 'sdl2' rather than 'sdl2-compat' for the same reason as in openkingdoms.
depends=('sdl2' 'glibc')
makedepends=('patchelf')
provides=('openkingdoms')
conflicts=('openkingdoms' 'openkingdoms-git')
options=('!debug')
install="${pkgname}.install"
source_x86_64=("https://github.com/OpenKingdoms/OpenKingdoms/releases/download/v${pkgver}/openkingdoms-${pkgver}-linux-${CARCH}.tar.gz")
# From the release's SHA256SUMS.
sha256sums_x86_64=('ccf855dc4af071a3d8e2be800d30d68d928136fb1a4d5aa9e55c3b0d0afc0fa0')

package() {
    cd "${srcdir}/OpenKingdoms"

    # Same names as the source packages: upstream's tak-re plus the name people
    # know it by. The bundled libSDL2 is left out, and the RUNPATH ($ORIGIN) that
    # pointed at it goes too, so the binary in /usr/bin uses the system SDL2.
    install -Dm755 OpenKingdoms "${pkgdir}/usr/bin/tak-re"
    patchelf --remove-rpath "${pkgdir}/usr/bin/tak-re"
    ln -s tak-re "${pkgdir}/usr/bin/openkingdoms"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 THIRD-PARTY.txt "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY.txt"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 ASSETS.md "${pkgdir}/usr/share/doc/${pkgname}/ASSETS.md"
    install -Dm644 HOW-TO-RUN.txt "${pkgdir}/usr/share/doc/${pkgname}/HOW-TO-RUN.txt"

    # No icon is shipped: the game's own icon lives in the original data, which
    # is copyrighted and must not be redistributed. A stock category icon is used.
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/openkingdoms.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Version=1.0
Name=OpenKingdoms
GenericName=Real-time strategy
Comment=Engine for Total Annihilation: Kingdoms (needs your own copy of the game)
Exec=openkingdoms
Icon=applications-games
Terminal=false
Categories=Game;StrategyGame;
Keywords=kingdoms;total;annihilation;rts;cavedog;
EOF
}
