# Maintainer: Mianling AI <karentia@maoertech.cn>
#
# 面灵AI 面试助手是闭源产品，安装包由发版 CI 构建后上传到自有 storage（storage2.maoertech.cn），
# 下载 URL 由版本号确定性推导。本包是重打包官方预编译 .deb 的 -bin 包。
#
# pkgver 与 sha256sums 由发版工作流（.github/workflows/desktop-release.yml 的 publish-aur 任务）
# 在每次发版时自动改写并推送到 AUR，不要手改。
pkgname=mianling-ai-bin
pkgver=0.3.42
pkgrel=1
pkgdesc="面灵AI — 实时面试辅助与在线笔试助手（社区支持版）"
arch=('x86_64')
url="https://www.mianlingai.com/doc/linux-support"
license=('LicenseRef-proprietary')
depends=('webkit2gtk-4.1' 'gtk3' 'libpulse')
optdepends=(
  'spectacle: KDE Wayland 截屏'
  'grim: wlroots Wayland（Hyprland / Sway）截屏'
  'imagemagick: X11 截屏（import）'
  'maim: X11 截屏备选'
  'scrot: X11 截屏备选'
)
provides=('mianling-ai')
conflicts=('mianling-ai')
options=('!strip' '!debug')
install="${pkgname}.install"
source=("mianling-exam-${pkgver}-amd64.deb::https://storage2.maoertech.cn/desktop/mianling-exam-${pkgver}-amd64.deb")
noextract=("mianling-exam-${pkgver}-amd64.deb")
sha256sums=('6f59d6482cc6eef13ae2ecb79e31ee53440d7ffee29dcfdb35cda3f3c36eb615')

package() {
  cd "$srcdir"
  bsdtar -xf "mianling-exam-${pkgver}-amd64.deb"
  bsdtar -xf data.tar.*

  install -Dm755 "usr/bin/mianling-ai" "$pkgdir/usr/bin/mianling-ai"
  install -Dm644 "usr/share/applications/mianling-ai.desktop" \
    "$pkgdir/usr/share/applications/mianling-ai.desktop"

  for icon in usr/share/icons/hicolor/*/apps/mianling-ai.png; do
    [[ -e "$icon" ]] || continue
    install -Dm644 "$icon" "$pkgdir/$icon"
  done
}
