# Maintainer: pika02 <pikakolendo02 at gmail dot com>

pkgname=codebabby-cn-bin
pkgver=5.2.0.27
pkgrel=1
pkgdesc='CodeBabby CN standalone desktop panel for WorkBuddy Code CN (Linux DEB repack)'
arch=('x86_64' 'aarch64')
url='https://github.com/M87shaonv/WorkBabby'
license=('AGPL-3.0-or-later')
depends=('bash' 'ca-certificates' 'curl' 'gcc-libs' 'glibc' 'hicolor-icon-theme'
         'procps-ng' 'util-linux' 'xdg-utils')
optdepends=('codebuddy-ide-cn: CodeBuddy CN desktop client enhanced by CodeBabby CN'
            'zenity: graphical launcher dialogs (channel menu, restart confirmation, wallpaper folder picker)'
            'gtk3: native window shell (falls back to browser window if missing)'
            'webkit2gtk-4.1: native window shell (falls back to browser window if missing)')
provides=('codebabby-cn' 'codebabby-cn-m87-bin' 'codedaddy-cn-m87-bin' 'codedaddy-cn')
conflicts=('codebabby-cn' 'codebabby-cn-m87-bin' 'codedaddy-cn-m87-bin' 'codedaddy-cn')
replaces=('codebabby-cn-m87-bin' 'codedaddy-cn-m87-bin')
options=('!strip' '!debug')
noextract=("CodeBabby-CN_${pkgver}_amd64.deb" "CodeBabby-CN_${pkgver}_arm64.deb")
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("CodeBabby-CN_${pkgver}_amd64.deb::${_dl}/CodeBabby-CN_${pkgver}_amd64.deb")
source_aarch64=("CodeBabby-CN_${pkgver}_arm64.deb::${_dl}/CodeBabby-CN_${pkgver}_arm64.deb")
sha256sums_x86_64=('46aad494e2303a5e4d0093974cf6f8fbe57a8fa5cc140c1764b07e88dceda48a')
sha256sums_aarch64=('568d0547e1230e36a7945b69074606c2148c708b79dc49404a2b4a88af9676f9')

package() {
  local _deb
  case "$CARCH" in
    x86_64)  _deb="CodeBabby-CN_${pkgver}_amd64.deb" ;;
    aarch64) _deb="CodeBabby-CN_${pkgver}_arm64.deb" ;;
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

  # 1) Default icon fallback: point install-desktop-linux.sh at "codebabby-cn"
  #    instead of "workbuddy" so the launcher uses CodeBabby CN's own icon.
  local _launcher="$pkgdir/opt/codebabby-cn/scripts/install-desktop-linux.sh"
  grep -q 'ICON_VALUE="workbuddy"' "$_launcher" || {
    printf >&2 '==> ERROR: Upstream install-desktop-linux.sh no longer matches ICON_VALUE="workbuddy" anchor\n'
    return 1
  }
  sed -i \
    -e 's|# 图标：优先用自带 PNG；缺失时退回系统已有的 workbuddy 图标名|# 图标：优先用自带 PNG；缺失时退回系统 hicolor 中的 codebabby-cn 图标（由官方 DEB 提供）|' \
    -e 's|ICON_VALUE="workbuddy"|ICON_VALUE="codebabby-cn"|' \
    "$_launcher"

  # 2) Make "codebabby-cn" icon resolvable under hicolor (index.theme caps at 512x512 + scalable).
  install -Dm644 "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/codebabby-cn.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/codebabby-cn.png"
  install -Dm644 "$pkgdir/opt/codebabby-cn/scripts/assets/workbabby-app-icon-source.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/codebabby-cn.svg"

  # 3) Install upstream license and attribution files into standard Arch license dir.
  install -Dm644 "$pkgdir/usr/share/doc/codebabby-cn/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/usr/share/doc/codebabby-cn/LICENSE.AGPL-3.0.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.AGPL-3.0.txt"
  install -Dm644 "$pkgdir/usr/share/doc/codebabby-cn/NOTICE" \
    "$pkgdir/usr/share/licenses/$pkgname/NOTICE"

  # 4) Old-brand path compatibility (matches upstream DEB postinst).
  ln -s codebabby-cn "$pkgdir/opt/codedaddy-cn"
}
