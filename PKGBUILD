# Maintainer: pika02 <pikakolendo02 at gmail dot com>

pkgname=workbabby-cn-bin
pkgver=5.2.0.27
pkgrel=1
pkgdesc='WorkBabby CN standalone desktop panel for WorkBuddy CN (Linux DEB repack)'
arch=('x86_64' 'aarch64')
url='https://github.com/M87shaonv/WorkBabby'
license=('AGPL-3.0-or-later')
depends=('bash' 'ca-certificates' 'curl' 'gcc-libs' 'glibc' 'hicolor-icon-theme'
         'procps-ng' 'util-linux' 'xdg-utils')
optdepends=('workbuddy-cn-bin: WorkBuddy CN desktop client enhanced by WorkBabby CN'
            'workbuddy: alternative WorkBuddy desktop client enhanced by WorkBabby CN'
            'workbuddy-agent: alternative WorkBuddy client; conflicts with workbuddy, install either one'
            'zenity: graphical launcher dialogs (channel menu, restart confirmation, wallpaper folder picker)'
            'gtk3: native window shell (falls back to browser window if missing)'
            'webkit2gtk-4.1: native window shell (falls back to browser window if missing)')
provides=('workbabby-cn' 'workbabby-cn-m87-bin' 'workdaddy-cn-m87-bin' 'workdaddy-cn' 'workdaddy')
conflicts=('workbabby-cn' 'workbabby-cn-m87-bin' 'workdaddy-cn-m87-bin' 'workdaddy-cn' 'workdaddy')
replaces=('workbabby-cn-m87-bin' 'workdaddy-cn-m87-bin' 'workdaddy-m87-bin')
options=('!strip' '!debug')
noextract=("WorkBabby-CN_${pkgver}_amd64.deb" "WorkBabby-CN_${pkgver}_arm64.deb")
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("WorkBabby-CN_${pkgver}_amd64.deb::${_dl}/WorkBabby-CN_${pkgver}_amd64.deb")
source_aarch64=("WorkBabby-CN_${pkgver}_arm64.deb::${_dl}/WorkBabby-CN_${pkgver}_arm64.deb")
sha256sums_x86_64=('92ca08fd18eb7ca3f62f3b7ef2300c43d0e51dc9f686112f25185f45c000a31b')
sha256sums_aarch64=('022bc6dfde3fed521dc991260f097a90da755e06d67dd6e6672e310745cb5bda')

package() {
  local _deb
  case "$CARCH" in
    x86_64)  _deb="WorkBabby-CN_${pkgver}_amd64.deb" ;;
    aarch64) _deb="WorkBabby-CN_${pkgver}_arm64.deb" ;;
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

  # 1) Default icon fallback: point install-desktop-linux.sh at "workbabby-cn"
  #    instead of "workbuddy" so the launcher uses WorkBabby CN's own icon.
  local _launcher="$pkgdir/opt/workbabby/scripts/install-desktop-linux.sh"
  grep -q 'ICON_VALUE="workbuddy"' "$_launcher" || {
    printf >&2 '==> ERROR: Upstream install-desktop-linux.sh no longer matches ICON_VALUE="workbuddy" anchor\n'
    return 1
  }
  sed -i \
    -e 's|# 图标：优先用自带 PNG；缺失时退回系统已有的 workbuddy 图标名|# 图标：优先用自带 PNG；缺失时退回系统 hicolor 中的 workbabby-cn 图标（由官方 DEB 提供）|' \
    -e 's|ICON_VALUE="workbuddy"|ICON_VALUE="workbabby-cn"|' \
    "$_launcher"

  # 2) Make "workbabby-cn" icon resolvable under hicolor (index.theme caps at 512x512 + scalable).
  install -Dm644 "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/workbabby-cn.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/workbabby-cn.png"
  install -Dm644 "$pkgdir/opt/workbabby/scripts/assets/workbabby-app-icon-source.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/workbabby-cn.svg"

  # 3) Install upstream license and attribution files into standard Arch license dir.
  install -Dm644 "$pkgdir/usr/share/doc/workbabby-cn/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/usr/share/doc/workbabby-cn/LICENSE.AGPL-3.0.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.AGPL-3.0.txt"
  install -Dm644 "$pkgdir/usr/share/doc/workbabby-cn/NOTICE" \
    "$pkgdir/usr/share/licenses/$pkgname/NOTICE"

  # 4) Old-brand path compatibility (matches upstream DEB postinst).
  ln -s workbabby "$pkgdir/opt/workdaddy"
}
