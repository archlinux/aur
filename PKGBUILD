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
_version=2026.12.0-rc.12
_web=2026.12.0-rc.12
pkgver=2026.12.0rc12
pkgrel=1
pkgdesc="An agent harness that's user-friendly, RAM-efficient, good-looking and extensible."
arch=('x86_64' 'aarch64')
url='https://github.com/miyu-agent/miyu'
license=('AGPL-3.0-or-later')
depends=('gtk3' 'cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'gcc-libs')
# 过渡（issue #81）：rc.6 到 rc.10 的 miyu-tui、miyu-agent 要求核心「等于」那一版，paru 一个个升时先装新核心会被已装的旧包拦住。
# 这里另外声明自己也满足那几个确切的旧版本，旧包在升级途中照样满足；rc.11 起依赖都是 >=，正式版发出以后删掉这几项。
provides=("miyu-core=${pkgver}" "miyu-webui=${pkgver}" "miyu-applet=${pkgver}" 'miyu-core=2026.11.0rc6' 'miyu-core=2026.11.0rc7' 'miyu-core=2026.11.0rc8' 'miyu-core=2026.11.0rc9' 'miyu-core=2026.11.0rc10')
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
sha256sums_x86_64=('43d488de0cab59277f527f4f5ff7ffe61ce0fb27b1bb4c66881bcb61984ba468'
                   '9aebd0449a745d5b6883553b68d92787759026e649a257b79805f64180a4c690'
                   '8b100a7ac5b6aa305fb1aeffbf85767e8010d4a4d9b29aff51715df450527b10')
sha256sums_aarch64=('b4a1cf99541e0608680025be3eb793d48ac2bae701f4ad0350d340696cebf585'
                    '63d3923d228d3b012a80f9b653b57492405bc8a9c04d6cf1655c3118dab30dad'
                    '63959d410c2027e71d7527b273806daacfd8e425adf2ec4ee0a8939eb02675e7')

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
