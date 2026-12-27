# Maintainer: pika02 <pikakolendo02 at gmail dot com>

pkgname=codedaddy-cn-m87-bin
pkgver=5.2.0.23
pkgrel=1
pkgdesc='CodeBuddy CN desktop enhancement assistant (CodeDaddy CN M87 community fork, Linux DEB repack)'
arch=('x86_64' 'aarch64')
url='https://github.com/M87shaonv/workdaddy-M87'
license=('AGPL-3.0-or-later')
depends=('bash' 'ca-certificates' 'curl' 'gcc-libs' 'glibc' 'hicolor-icon-theme'
         'procps-ng' 'util-linux' 'xdg-utils')
optdepends=('codebuddy-ide-cn: CodeBuddy CN desktop client enhanced by CodeDaddy CN'
            'zenity: graphical launcher dialogs (channel menu, restart confirmation, wallpaper folder picker)')
provides=('codedaddy-cn')
conflicts=('codedaddy-cn')
options=('!strip' '!debug')
noextract=("CodeDaddy-CN_${pkgver}_amd64.deb" "CodeDaddy-CN_${pkgver}_arm64.deb")
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("CodeDaddy-CN_${pkgver}_amd64.deb::${_dl}/CodeDaddy-CN_${pkgver}_amd64.deb")
source_aarch64=("CodeDaddy-CN_${pkgver}_arm64.deb::${_dl}/CodeDaddy-CN_${pkgver}_arm64.deb")
sha256sums_x86_64=('f187c2c870bfc243c200216d804dcb82d910b99053e6ef3b20fff3394ce3ebfe')
sha256sums_aarch64=('ba1721b96982a5d7622b287d584092c08e9faf424809209505e3180f99360cfb')

package() {
  local _deb
  case "$CARCH" in
    x86_64)  _deb="CodeDaddy-CN_${pkgver}_amd64.deb" ;;
    aarch64) _deb="CodeDaddy-CN_${pkgver}_arm64.deb" ;;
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

  # 1) Default icon fallback: point install-desktop-linux.sh at "codedaddy-cn"
  #    instead of "workbuddy" so the launcher uses CodeDaddy CN's own icon.
  #    (M87 ships native daemon-exit.js shutdown monitoring.)
  local _launcher="$pkgdir/opt/codedaddy-cn/scripts/install-desktop-linux.sh"
  grep -q 'ICON_VALUE="workbuddy"' "$_launcher" || {
    printf >&2 '==> ERROR: Upstream install-desktop-linux.sh no longer matches ICON_VALUE="workbuddy" anchor\n'
    return 1
  }
  sed -i \
    -e 's|# 图标：优先用自带 PNG；缺失时退回系统已有的 workbuddy 图标名|# 图标：优先用自带 PNG；缺失时退回系统 hicolor 中的 codedaddy-cn 图标（由官方 DEB 提供）|' \
    -e 's|ICON_VALUE="workbuddy"|ICON_VALUE="codedaddy-cn"|' \
    "$_launcher"

  # 2) Make "codedaddy-cn" icon resolvable under hicolor (index.theme caps at 512x512 + scalable).
  install -Dm644 "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/codedaddy-cn.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/codedaddy-cn.png"
  install -Dm644 "$pkgdir/opt/codedaddy-cn/scripts/assets/workdaddy-app-icon-source.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/codedaddy-cn.svg"

  # 3) Install upstream license and attribution files into standard Arch license dir.
  install -Dm644 "$pkgdir/usr/share/doc/codedaddy-cn/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/usr/share/doc/codedaddy-cn/LICENSE.AGPL-3.0.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.AGPL-3.0.txt"
  install -Dm644 "$pkgdir/usr/share/doc/codedaddy-cn/NOTICE" \
    "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
