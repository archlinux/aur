# Maintainer: SHORiN <shorin@users.noreply.github.com>
#
# Miyu 的桌面版（施工 RL-9，打包施工单 v2 第四节）：核心、网页、托盘装在一个包里，写明「提供」三个零件，并且和它们互斥、替换它们。
# 先装了终端版（miyu-core、miyu-tui、miyu-agent）再装它，pacman 问要不要删掉 miyu-core，答「是」以后终端由它提供的核心满足，
# 机器上只有一份核心。三个零件必须和它同一版。
# 这个文件是模板（AUR 和 Release 里的 pacman 包共用一份），由 `cargo xtask packaging` 或者 `cargo xtask linux-packages` 填好版本、
# 哈希再用；别手改填出来的那份。
#
# 照核心的 Release 下三份零件：核心整层放进 /usr/lib/miyu/、/usr/bin/miyu 链过去、旁边写 install.toml；网页的包文件夹放进
# /usr/share/miyu/packages/webui/；托盘照 /usr 摆好的整层拷进 /usr。`replaces` 只有 `pacman -Syu` 读同步库时用，-U 和 AUR 不用。

pkgname=miyu-agent-desktop
_version=2026.11.0-rc.6
_web=2026.11.0-rc.6
pkgver=2026.11.0rc6
pkgrel=1
pkgdesc='Miyu, an AI assistant that runs on your own computer: the core with the web interface and the tray app'
arch=('x86_64' 'aarch64')
url='https://github.com/miyu-agent/miyu'
license=('AGPL-3.0-or-later')
depends=('gtk3' 'cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'gcc-libs')
provides=("miyu-core=${pkgver}" "miyu-webui=${pkgver}" "miyu-applet=${pkgver}")
conflicts=('miyu<2026' 'miyu-core' 'miyu-webui' 'miyu-applet')
replaces=('miyu-core' 'miyu-webui' 'miyu-applet')
options=('!strip' '!debug')
_release="${url}/releases/download/v${_version}"
source_x86_64=("miyu-core-${_version}-linux-x86_64.tar.gz::${_release}/miyu-core-${_version}-linux-x86_64.tar.gz"
               "miyu-webui-${_web}-linux-x86_64.tar.gz::${_release}/webui-${_web}-linux-x86_64.tar.gz"
               "miyu-applet-${_version}-linux-x86_64.tar.gz::${_release}/miyu-applet-${_version}-linux-x86_64.tar.gz")
source_aarch64=("miyu-core-${_version}-linux-aarch64.tar.gz::${_release}/miyu-core-${_version}-linux-aarch64.tar.gz"
                "miyu-webui-${_web}-linux-aarch64.tar.gz::${_release}/webui-${_web}-linux-aarch64.tar.gz"
                "miyu-applet-${_version}-linux-aarch64.tar.gz::${_release}/miyu-applet-${_version}-linux-aarch64.tar.gz")
sha256sums_x86_64=('3e163c13a14a184b0dc2e9b42533888f858992b56d3090e77d6113a0e22d23d9'
                   '33de242d8a4cd2c1782543e8a40c8da119358a065e932badebfcce5af39bb66d'
                   '0b94e96092569000d0aff86aa3d8d4d8fbe61c95d43088794d49cbf97c1f61b1')
sha256sums_aarch64=('3e759597cc380c79591862e4acc701c2a76c79dfa41d71d6998c2c075eaf2896'
                    'bc97bfec520656253d645e4b67b5cf59c9b9900743c6b5696876c67fc7ecafd9'
                    'c346e24bdae86e4f209ba15929aee0169b203b6a8558469a9d9aec2be90ed1fb')

package() {
  local core="miyu-core-${_version}-linux-${CARCH}"
  install -d "${pkgdir}/usr/lib/miyu" "${pkgdir}/usr/bin" "${pkgdir}/usr/share/miyu/packages"
  cp -a "${core}/." "${pkgdir}/usr/lib/miyu/"
  printf '# miyu-agent-desktop 的 pacman 包装的：miyu upgrade 照 channel 认装法。\nchannel = "aur"\n' > "${pkgdir}/usr/lib/miyu/install.toml"
  ln -s /usr/lib/miyu/miyu "${pkgdir}/usr/bin/miyu"
  cp -a webui "${pkgdir}/usr/share/miyu/packages/"
  cp -a "miyu-applet-${_version}-linux-${CARCH}/." "${pkgdir}/usr/"
  install -Dm644 "${core}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/share/mime/packages"
  cat > "${pkgdir}/usr/share/mime/packages/miyu.xml" <<'XML'
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="application/x-zstd-compressed-tar">
    <glob pattern="*.miyu" weight="80"/>
  </mime-type>
</mime-info>
XML
}
