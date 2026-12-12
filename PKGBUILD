# Maintainer: Piliii <naifmohsenaziz@gmail.com>
pkgname=librenotes-bin
pkgver=1.7.5
pkgrel=2
pkgdesc="Private, self-hosted, end-to-end encrypted note-taking app"
arch=('x86_64')
url="https://github.com/Piliii/LibreNotes"
license=('AGPL-3.0-only')
depends=('gtk3' 'libkeybinder3')
optdepends=('xdg-utils: open links from notes'
            'libsecret: secret-tool, for librenotes-cli to read the note key')
provides=('librenotes')
conflicts=('librenotes')
# dart compile exe appends its program to the ELF; strip would cut it off (lnotes: "not an AOT snapshot")
options=('!strip')

source_x86_64=("${pkgname}-${pkgver}-linux-x86_64.tar.gz::https://github.com/Piliii/LibreNotes/releases/download/v${pkgver}/LibreNotes-${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('1454b938417794e589035400c7812788270c2e15db71a0d628bfb5e38e7a834a')

package() {
  # Flutter bundle — keep internal layout intact; binary uses $ORIGIN/lib and data/
  install -dm755 "$pkgdir/opt/librenotes"
  cp -r librenotes/. "$pkgdir/opt/librenotes/"

  # Launcher wrapper so 'librenotes' works from PATH
  install -dm755 "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/librenotes" <<'EOF'
#!/bin/bash
cd /opt/librenotes
exec ./librenotes "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/librenotes"

  # librenotes-cli (+ lnotes alias): read-only terminal access to notes
  ln -s /opt/librenotes/librenotes-cli "$pkgdir/usr/bin/librenotes-cli"
  ln -s /opt/librenotes/librenotes-cli "$pkgdir/usr/bin/lnotes"

  # Desktop entry, icon, AppStream metadata
  install -Dm644 librenotes/dev.librenotes.app.desktop \
    "$pkgdir/usr/share/applications/dev.librenotes.app.desktop"
  install -Dm644 librenotes/dev.librenotes.app.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/dev.librenotes.app.png"
  install -Dm644 librenotes/dev.librenotes.app.appdata.xml \
    "$pkgdir/usr/share/metainfo/dev.librenotes.app.appdata.xml"
}
