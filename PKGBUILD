# Maintainer: Andy <this.is.apb@gmail.com>
pkgname=hermes-conduit-desktop-bin
_appname=hermes-conduit
pkgver=1.2.0
pkgrel=1
pkgdesc="Conduit: desktop client for Hermes Agent (chats, bots, Quick Ask, voice)"
arch=('x86_64' 'aarch64')
url="https://hermesconduit.app/desktop/"
license=('MIT')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss' 'libnotify' 'hicolor-icon-theme')
optdepends=('libappindicator-gtk3: tray icon on some desktops')
provides=('hermes-conduit-desktop')
conflicts=('hermes-conduit-desktop')
options=('!strip' '!debug')
_gh="https://github.com/kaishi00/hermes-conduit-desktop"
source_x86_64=("Conduit-${pkgver}-x86_64.AppImage::${_gh}/releases/download/v${pkgver}/Conduit-linux-x86_64.AppImage")
source_aarch64=("Conduit-${pkgver}-aarch64.AppImage::${_gh}/releases/download/v${pkgver}/Conduit-linux-arm64.AppImage")
source=("LICENSE::https://raw.githubusercontent.com/kaishi00/hermes-conduit-desktop/v${pkgver}/LICENSE")
sha256sums=('SKIP')
sha256sums_x86_64=('0c4159afefed098af481cc75174b599a16f5bac4b2f8a6b0574c5c5558f5e868')
sha256sums_aarch64=('a380e74d7e1f09f36445bf9f24e82ed70672adac721f1011539e86b9a2896d3b')
noextract=("Conduit-${pkgver}-${CARCH}.AppImage")

prepare() {
  cd "$srcdir"
  rm -rf squashfs-root
  chmod +x "Conduit-${pkgver}-${CARCH}.AppImage"
  "./Conduit-${pkgver}-${CARCH}.AppImage" --appimage-extract >/dev/null
}

package() {
  cd "$srcdir/squashfs-root"

  # electron-builder layout: top-level <name>.desktop whose Exec= is "AppRun ..."
  local _desktop _bin
  _desktop=$(find . -maxdepth 1 -name '*.desktop' | head -n1)
  [[ -n $_desktop ]] || { error "no .desktop file in AppImage"; return 1; }
  # The real Electron binary sits next to AppRun; take the executable ELF that isn't a helper
  _bin=$(find . -maxdepth 1 -type f -perm -u+x ! -name AppRun ! -name 'chrome*' ! -name '*.so*' \
           -exec sh -c 'head -c4 "$1" | grep -q ELF' _ {} \; -print | head -n1)
  [[ -n $_bin ]] || { error "could not find app binary"; return 1; }
  _bin=${_bin#./}

  # App files -> /opt (drop AppImage-only bits)
  install -d "$pkgdir/opt/$_appname"
  cp -a . "$pkgdir/opt/$_appname/"
  rm -rf "$pkgdir/opt/$_appname"/{AppRun,.DirIcon,usr/share/icons,*.desktop}
  [[ -f "$pkgdir/opt/$_appname/chrome-sandbox" ]] && chmod 4755 "$pkgdir/opt/$_appname/chrome-sandbox"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/opt/$_appname"

  # Launcher. Running outside an AppImage ($APPIMAGE unset) makes electron-updater
  # skip self-updates, so pacman stays in charge of the version.
  install -d "$pkgdir/usr/bin"
  ln -s "/opt/$_appname/$_bin" "$pkgdir/usr/bin/$_appname"

  # Desktop entry, pointed at the launcher
  sed -E "s|^Exec=AppRun( --no-sandbox)?|Exec=$_appname|; s|^Exec=[^ ]*AppRun|Exec=$_appname|; /^X-AppImage-/d" \
    "$_desktop" > "$srcdir/$_appname.desktop"
  install -Dm644 "$srcdir/$_appname.desktop" "$pkgdir/usr/share/applications/$_appname.desktop"

  # Icons
  if [[ -d usr/share/icons ]]; then
    install -d "$pkgdir/usr/share/icons"
    cp -a usr/share/icons/. "$pkgdir/usr/share/icons/"
    find "$pkgdir/usr/share/icons" -type d -exec chmod 755 {} + -o -type f -exec chmod 644 {} +
  fi

  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
