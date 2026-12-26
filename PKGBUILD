# Maintainer: Loong <xiaoyueban@nmgjg.com.cn>
# SPDX-License-Identifier: 0BSD
# Community package, maintained in my spare time. Co-maintainers and handovers
# welcome: leave an AUR comment or email me. If inactive, please follow the
# standard AUR orphan request process.

pkgname=hermes-light-canary-bin
pkgver=1.1.1.r20261226064437
pkgrel=1
pkgdesc='Remote-only Hermes Agent desktop client (upstream Linux Light Canary)'
arch=('x86_64' 'aarch64')
url='https://github.com/NousResearch/hermes-agent'
license=('MIT')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3'
         'hicolor-icon-theme' 'libcups' 'libdrm' 'libnotify' 'libsecret' 'libx11'
         'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
         'libxrandr' 'libxss' 'libxtst' 'mesa' 'nspr' 'nss' 'pango' 'xdg-utils')
options=('!strip' '!debug' '!lto')
makedepends=('7zip')
provides=('hermes-light-canary')
conflicts=('hermes-light-canary')
_base=1.1.1
_stamp=20261226T064437Z
_commit=fa0f875fe45618a224f0d054f6bc36d11fd7a989
_release="https://hermes-assets.nousresearch.com/releases/tag/canary.${_stamp}-v${_base}"
_image="HermesLight-${_base}_canary.${_stamp}-linux"
source=("$pkgname-$_commit-LICENSE::https://raw.githubusercontent.com/NousResearch/hermes-agent/$_commit/LICENSE")
source_x86_64=("$_release/$_image-x86_64.AppImage")
source_aarch64=("$_release/$_image-arm64.AppImage")
noextract=("$_image-x86_64.AppImage" "$_image-arm64.AppImage")
sha512sums=('014b36185bae45ed5575d3c2b1eb0937d6bb8b647052bd2509a220242a39c56994d2c032b8924e3b81aab4475c15939e8247e9fff8233e33ccc289d953f2587b')
sha512sums_x86_64=('b6884f66559fdf1a4a92aa0a61fb6bdb55f73db90cba0e83db463b9cb1e9c8c00bbde6e87e217d436629b958773a2f762fbd5414cc728c442916b20684647641')
sha512sums_aarch64=('a8f73a5979cf304289ef4768d7bb3c6339913a9e88ce5db1757d0c8e530087880c97f2cba266d56131049b2d1193471c3f6a3bc29aa29cbe395847aae1be3b58')

package() {
  local cpu=$CARCH id=com.nousresearch.hermes-light-canary
  local opt="$pkgdir/opt/hermes-light-canary" icon size
  [[ $cpu != aarch64 ]] || cpu=arm64
  install -d "$opt" "$pkgdir/usr/bin" "$pkgdir/usr/share/applications"
  # Extract without executing the AppImage or shipping its compatibility libraries.
  7z x -y -o"$opt" "$_image-$cpu.AppImage" '-x!usr/lib' '-x!AppRun' \
    '-x!.DirIcon' '-x!*.desktop' '-x!Hermes Light Canary.png' '-x!resources/app-update.yml'
  [[ -x "$opt/Hermes Light Canary" && ! -e "$opt/resources/agent-payload" ]] || return 1
  local meta="$opt/resources/install-stamp.json"
  grep -Fq '"payload": "light"' "$meta" || return 1
  grep -Fq "\"commit\": \"$_commit\"" "$meta" || return 1
  # pacman owns these files, not the AppImage updater.
  sed -i 's/"updateMechanism": "electron-updater"/"updateMechanism": "external"/' "$meta"
  grep -Fq '"updateMechanism": "external"' "$meta" || return 1
  chmod 755 "$opt/chrome-sandbox"
  ln -s '/opt/hermes-light-canary/Hermes Light Canary' "$pkgdir/usr/bin/hermes-light-canary"
  for icon in "$opt"/usr/share/icons/hicolor/*/apps/'Hermes Light Canary.png'; do
    size=${icon%/apps/*}
    install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/${size##*/}/apps/$id.png"
  done
  rm -r "$opt/usr"
  install -Dm644 "$pkgname-$_commit-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  cat > "$pkgdir/usr/share/applications/$id.desktop" <<EOF
[Desktop Entry]
Name=Hermes Light Canary
Comment=Connect to a remote Hermes Agent
Exec=hermes-light-canary %U
Icon=$id
Terminal=false
Type=Application
StartupWMClass=$id
Categories=Development;
EOF
}
