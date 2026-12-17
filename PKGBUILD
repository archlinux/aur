# Maintainer: pika02 <pikakolendo02 at gmail dot com>

pkgname=workdaddy-m87-bin
pkgver=5.2.0.13
pkgrel=1
pkgdesc='WorkBuddy desktop enhancement assistant (WorkDaddy M87 community fork, Linux DEB repack)'
arch=('x86_64' 'aarch64')
url='https://github.com/M87shaonv/workdaddy-M87'
license=('AGPL-3.0-or-later')
depends=('bash' 'ca-certificates' 'curl' 'gcc-libs' 'glibc' 'hicolor-icon-theme'
         'procps-ng' 'util-linux' 'xdg-utils')
optdepends=('workbuddy: WorkBuddy desktop client enhanced by WorkDaddy'
            'workbuddy-agent: alternative WorkBuddy client; conflicts with workbuddy, install either one'
            'workbuddy-cn-bin: alternative WorkBuddy CN client'
            'zenity: graphical launcher dialogs (channel menu, restart confirmation, wallpaper folder picker)')
provides=('workdaddy')
conflicts=('workdaddy')
options=('!strip' '!debug')
noextract=("WorkDaddy_${pkgver}_amd64.deb" "WorkDaddy_${pkgver}_arm64.deb")
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("WorkDaddy_${pkgver}_amd64.deb::${_dl}/WorkDaddy_${pkgver}_amd64.deb")
source_aarch64=("WorkDaddy_${pkgver}_arm64.deb::${_dl}/WorkDaddy_${pkgver}_arm64.deb")
sha256sums_x86_64=('6933d5fd7b32d05802ba04cbce1ae32d004153bf83c6800946503c4e55de7fa9')
sha256sums_aarch64=('d625819e3f7137a7050dcd4433c55553e4fef9f6a7b515a55493c99c43402761')

package() {
  local _deb
  case "$CARCH" in
    x86_64)  _deb="WorkDaddy_${pkgver}_amd64.deb" ;;
    aarch64) _deb="WorkDaddy_${pkgver}_arm64.deb" ;;
    *)
      printf >&2 '==> ERROR: Unsupported architecture: %s\n' "$CARCH"
      return 1
      ;;
  esac

  # Detect data.tar.* dynamically (.zst on ubuntu-latest, .xz on older builds).
  local _data
  _data="$(bsdtar -tf "$srcdir/$_deb" | grep -m1 '^data\.tar\.')"
  if [[ -z "$_data" ]]; then
    printf >&2 '==> ERROR: Failed to locate data.tar.* inside %s\n' "$_deb"
    return 1
  fi
  bsdtar -xOf "$srcdir/$_deb" "$_data" | bsdtar --no-same-owner -xf - -C "$pkgdir"

  # 1) Default icon fallback: point install-desktop-linux.sh at "workdaddy"
  #    instead of "workbuddy" so the launcher uses WorkDaddy's own icon.
  #    (Unlike original WorkDaddy 1.x, M87 ships native daemon-exit.js shutdown
  #     monitoring, so no external exit-guard injection is needed here.)
  local _launcher="$pkgdir/opt/workdaddy/scripts/install-desktop-linux.sh"
  grep -q 'ICON_VALUE="workbuddy"' "$_launcher" || {
    printf >&2 '==> ERROR: Upstream install-desktop-linux.sh no longer matches ICON_VALUE="workbuddy" anchor\n'
    return 1
  }
  sed -i \
    -e 's|# 图标：优先用自带 PNG；缺失时退回系统已有的 workbuddy 图标名|# 图标：优先用自带 PNG；缺失时退回系统 hicolor 中的 workdaddy 图标（由官方 DEB 提供）|' \
    -e 's|ICON_VALUE="workbuddy"|ICON_VALUE="workdaddy"|' \
    "$_launcher"

  # 2) Make "workdaddy" icon resolvable under hicolor (index.theme caps at 512x512 + scalable).
  install -Dm644 "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/workdaddy.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/workdaddy.png"
  install -Dm644 "$pkgdir/opt/workdaddy/scripts/assets/workdaddy-app-icon-source.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/workdaddy.svg"

  # 3) Install upstream license and attribution files into standard Arch license dir.
  install -Dm644 "$pkgdir/usr/share/doc/workdaddy/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/usr/share/doc/workdaddy/LICENSE.AGPL-3.0.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.AGPL-3.0.txt"
  install -Dm644 "$pkgdir/usr/share/doc/workdaddy/NOTICE" \
    "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
