# Maintainer: SHORiN <shorin@users.noreply.github.com>
#
# Miyu 的桌面版：核心、网页、托盘装在一个包里，写明「提供」三个零件，并且和它们互斥、替换它们。
# 先装了终端版（miyu-core、miyu-tui、miyu-agent）再装它，pacman 问要不要删掉 miyu-core，答「是」以后终端由它提供的核心满足，
# 机器上只有一份核心。三个零件必须和它同一版。
# 这个文件是模板（AUR 和 Release 里的 pacman 包共用一份），由 `cargo xtask packaging` 或者 `cargo xtask linux-packages` 填好版本、
# 哈希再用；别手改填出来的那份。
#
# 照核心的 Release 下三份零件：核心整层放进 /usr/lib/miyu/、/usr/bin/miyu 链过去、旁边写 install.toml；网页的包文件夹放进
# /usr/share/miyu/packages/webui/；托盘照 /usr 摆好的整层拷进 /usr。`replaces` 只有 `pacman -Syu` 读同步库时用，-U 和 AUR 不用。

pkgname=miyu-agent-desktop
_version=2026.11.0-rc.7
_web=2026.11.0-rc.7
pkgver=2026.11.0rc7
pkgrel=1
pkgdesc="An agent harness that's user-friendly, RAM-efficient, good-looking and extensible."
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
sha256sums_x86_64=('977f89e24cac2ebcddb3396b90e0c07d9947dd83c3426e6ea526ddaaae2c69cc'
                   'f2b9314cd321a21154bedfee8845000a67933296b9ed74290f2d5b74aa50398e'
                   'a387adcba2e360e4c7a13c4f9b208e5fda0aea7e2943e30709bf1647bae7fb1a')
sha256sums_aarch64=('af9e7bf9e729a21daae89043eb7727f43ff116d7a714469677ed00ea2dc215d8'
                    '1318b9ccd3edb56fbffa39d918475723d1ecfe2f6fe883c6482efb68f8d5120e'
                    '0632a95102897bbf941bc9a1e4043eedc12a2daad91fa597523c6f7a3272dac7')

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
