# Maintainer: pika02 <pikakolendo02 at gmail dot com>

pkgname=workdaddy-cn-m87-bin
pkgver=5.2.0.24
pkgrel=1
pkgdesc='WorkBuddy CN desktop enhancement assistant (WorkDaddy CN M87 community fork, Linux DEB repack)'
arch=('x86_64' 'aarch64')
url='https://github.com/M87shaonv/workdaddy-M87'
license=('AGPL-3.0-or-later')
depends=('bash' 'ca-certificates' 'curl' 'gcc-libs' 'glibc' 'hicolor-icon-theme'
         'procps-ng' 'util-linux' 'xdg-utils')
optdepends=('workbuddy-cn-bin: WorkBuddy CN desktop client enhanced by WorkDaddy CN'
            'workbuddy: alternative WorkBuddy desktop client enhanced by WorkDaddy CN'
            'workbuddy-agent: alternative WorkBuddy client; conflicts with workbuddy, install either one'
            'zenity: graphical launcher dialogs (channel menu, restart confirmation, wallpaper folder picker)')
provides=('workdaddy' 'workdaddy-cn')
conflicts=('workdaddy' 'workdaddy-cn')
options=('!strip' '!debug')
noextract=("WorkDaddy-CN_${pkgver}_amd64.deb" "WorkDaddy-CN_${pkgver}_arm64.deb")
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("WorkDaddy-CN_${pkgver}_amd64.deb::${_dl}/WorkDaddy-CN_${pkgver}_amd64.deb")
source_aarch64=("WorkDaddy-CN_${pkgver}_arm64.deb::${_dl}/WorkDaddy-CN_${pkgver}_arm64.deb")
sha256sums_x86_64=('dcdfbfc3ebcd17b5728501535c3cf365857d04e11f4963aa89fed31b84fa90a7')
sha256sums_aarch64=('ac483ef5f5fcb0ba0868ea1f359be1fa5198c0701ddc3c7e16e12026de0350a8')

package() {
  local _deb
  case "$CARCH" in
    x86_64)  _deb="WorkDaddy-CN_${pkgver}_amd64.deb" ;;
    aarch64) _deb="WorkDaddy-CN_${pkgver}_arm64.deb" ;;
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

  # 1) Default icon fallback: point install-desktop-linux.sh at "workdaddy-cn"
  #    instead of "workbuddy" so the launcher uses WorkDaddy CN's own icon.
  #    (Unlike original WorkDaddy 1.x, M87 ships native daemon-exit.js shutdown
  #     monitoring, so no external exit-guard injection is needed here.)
  local _launcher="$pkgdir/opt/workdaddy/scripts/install-desktop-linux.sh"
  grep -q 'ICON_VALUE="workbuddy"' "$_launcher" || {
    printf >&2 '==> ERROR: Upstream install-desktop-linux.sh no longer matches ICON_VALUE="workbuddy" anchor\n'
    return 1
  }
  sed -i \
    -e 's|# 图标：优先用自带 PNG；缺失时退回系统已有的 workbuddy 图标名|# 图标：优先用自带 PNG；缺失时退回系统 hicolor 中的 workdaddy-cn 图标（由官方 DEB 提供）|' \
    -e 's|ICON_VALUE="workbuddy"|ICON_VALUE="workdaddy-cn"|' \
    "$_launcher"

  # 2) Make "workdaddy-cn" icon resolvable under hicolor (index.theme caps at 512x512 + scalable).
  install -Dm644 "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/workdaddy-cn.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/workdaddy-cn.png"
  install -Dm644 "$pkgdir/opt/workdaddy/scripts/assets/workdaddy-app-icon-source.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/workdaddy-cn.svg"

  # 3) Install upstream license and attribution files into standard Arch license dir.
  install -Dm644 "$pkgdir/usr/share/doc/workdaddy-cn/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/usr/share/doc/workdaddy-cn/LICENSE.AGPL-3.0.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.AGPL-3.0.txt"
  install -Dm644 "$pkgdir/usr/share/doc/workdaddy-cn/NOTICE" \
    "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
