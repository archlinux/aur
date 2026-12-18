# Maintainer: syl <arch@mail.roidagaubert.net>

pkgname=lumo
pkgver=0.5.12
pkgrel=1
pkgdesc="Official desktop client for Lumo, Proton's privacy-first AI assistant (built from source)"
arch=('x86_64')
url="https://github.com/ProtonLumo/lumo-desktop"
license=('GPL-3.0-only')
depends=('gtk3' 'webkit2gtk-4.1' 'glib2' 'cairo' 'gdk-pixbuf2' 'libsoup3'
         'dbus' 'libayatana-appindicator' 'glib-networking'
         'hicolor-icon-theme' 'xdg-utils')
makedepends=('rust' 'nodejs' 'npm' 'pkgconf' 'cmake')
optdepends=('gnome-keyring: stockage des identifiants'
            'kwallet: idem sous KDE')
provides=('lumo-desktop')
conflicts=('lumo-bin')
options=('!debug' '!lto')


_commit=54d374ad3db80d844e22fe67ba352b788728ac31
source=("$pkgname-$pkgver.tar.gz::https://github.com/ProtonLumo/lumo-desktop/archive/$_commit.tar.gz")
sha256sums=('de52945ab588763c6ed365e71108c84ce87e1194aa378ecd56c048fa0ea50ae1')

prepare() {
  cd "lumo-desktop-$_commit"
  export CARGO_HOME="$srcdir/cargo-home"
  export npm_config_cache="$srcdir/npm-cache"
  npm ci --legacy-peer-deps
  cargo fetch --locked --manifest-path src-tauri/Cargo.toml
}

build() {
  cd "lumo-desktop-$_commit"
  export CARGO_HOME="$srcdir/cargo-home"
  export npm_config_cache="$srcdir/npm-cache"
  export LUMO_URL="https://lumo.proton.me"
  npm run tauri build -- --no-bundle
}

package() {
  cd "lumo-desktop-$_commit"

  install -Dm755 src-tauri/target/release/lumo-desktop "$pkgdir/usr/bin/lumo-desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # .desktop
  # same as .deb officiel (cf. lumo-bin).
  install -d "$pkgdir/usr/share/applications"
  cat >> "$pkgdir/usr/share/applications/lumo.desktop" <<'EOF'
[Desktop Entry]
Categories=Office;
Comment=Lumo: your private assistant
Exec=lumo-desktop %u
StartupWMClass=lumo-desktop
Icon=lumo-desktop
Name=Lumo
Terminal=false
Type=Application
MimeType=x-scheme-handler/proton-lumo
EOF

  install -Dm644 src-tauri/icons/32x32.png       "$pkgdir/usr/share/icons/hicolor/32x32/apps/lumo-desktop.png"
  install -Dm644 src-tauri/icons/128x128.png     "$pkgdir/usr/share/icons/hicolor/128x128/apps/lumo-desktop.png"
  install -Dm644 src-tauri/icons/128x128@2x.png  "$pkgdir/usr/share/icons/hicolor/256x256@2/apps/lumo-desktop.png"
}
