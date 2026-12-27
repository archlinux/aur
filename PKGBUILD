# Maintainer: Andy <this.is.apb@gmail.com>
pkgname=hermes-conduit-desktop-bin
_appname=hermes-conduit
pkgver=1.2.6
pkgrel=1
pkgdesc="Conduit: desktop client for Hermes Agent (chats, bots, Quick Ask, voice)"
arch=('x86_64' 'aarch64')
url="https://hermesconduit.app/desktop/"
license=('MIT')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss' 'libnotify' 'hicolor-icon-theme' 'libsecret')
optdepends=('gnome-keyring: persistent sign-ins under Hyprland via Secret Service'
            'libappindicator-gtk3: tray icon on some desktops')
provides=('hermes-conduit-desktop')
conflicts=('hermes-conduit-desktop')
options=('!strip' '!debug')
_gh="https://github.com/kaishi00/hermes-conduit-desktop"
source_x86_64=("Conduit-${pkgver}-x86_64.AppImage::${_gh}/releases/download/v${pkgver}/Conduit-linux-x86_64.AppImage")
source_aarch64=("Conduit-${pkgver}-aarch64.AppImage::${_gh}/releases/download/v${pkgver}/Conduit-linux-arm64.AppImage")
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/kaishi00/hermes-conduit-desktop/v${pkgver}/LICENSE")
sha256sums=('a79909e43affaf08d52a35ea44dfb52ee23fff5281eb241d2c97fca23bc5b91b')
sha256sums_x86_64=('92a9adbd87065289cf8ce0aa3483386bf70c251c2f986e6d8a5bf2a83eacd352')
sha256sums_aarch64=('7ffbbce81886a83179ab11c386cabb444d00f23ba44fca54fdd8a2d4da6ac9d5')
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
  # Electron defaults to basic_text on Hyprland; Conduit refuses that backend.
  {
    printf '%s\n' '#!/bin/sh' 'case ":${XDG_CURRENT_DESKTOP:-}:" in' \
      '  *:Hyprland:*|*:hyprland:*) set -- --password-store=gnome-libsecret "$@" ;;' 'esac'
    printf 'exec "/opt/%s/%s" "$@"\n' "$_appname" "$_bin"
  } > "$pkgdir/usr/bin/$_appname"
  chmod 755 "$pkgdir/usr/bin/$_appname"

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

  install -Dm644 "$srcdir/LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}