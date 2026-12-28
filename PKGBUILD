# Maintainer: duanluan <duanluan@outlook.com>
#
# BongoCat 上游（vladelaina/BongoCat）对 Linux 只发预编译产物（GitHub Release
# 的 tar.gz / AppImage），按 docs/aur-packaging-rules.md 第 1 节，用预编译产物
# 的包加 -bin 后缀。Linux 产物只有 x86_64，所以本包只支持 x86_64。
#
# 包名取 bongocat-bin（上游仓库名 BongoCat 直接小写），不写 provides/conflicts：
# AUR 上已有的 bongo-cat 指向另一个同名项目（ayangweb/BongoCat，Tauri 版），
# bongocat 指向 wayland-bongocat，都与本包上游无关，声明冲突会挡住不相干的包。

pkgname=bongocat-bin
_pkgname=bongocat
pkgver=1.15.0
pkgrel=1
pkgdesc='Interactive desktop pet cat that reacts to keyboard and mouse input (prebuilt binary)'
arch=('x86_64')
url='https://github.com/vladelaina/BongoCat'
license=('AGPL-3.0-only')
depends=(
  'curl'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libx11'
  'libxfixes'
  'libxi'
)
options=('!strip')
source=('LICENSE')
source_x86_64=("BongoCat-${pkgver}-linux-x64.tar.gz::https://github.com/vladelaina/BongoCat/releases/download/v${pkgver}/BongoCat-${pkgver}-linux-x64.tar.gz")
sha256sums=('6f50364d313cd4f7df4c5371edce7c9890fc9852b73ddcc15fc3338beab91f08')
sha256sums_x86_64=('75bad32de3db9b8993d5211bdeeb923fd9c736fcf9c894bee5fe7c2eaf18cda9')

package() {
  local app_root="${pkgdir}/opt/${pkgname}"
  local bundle_dir="${srcdir}/BongoCat-${pkgver}-linux-x64"

  install -dm755 "${app_root}" "${pkgdir}/usr/bin"
  cp -a "${bundle_dir}/." "${app_root}/"

  find "${app_root}" -type d -exec chmod 755 '{}' +
  find "${app_root}" -type f -exec chmod 644 '{}' +
  chmod 755 "${app_root}/BongoCat"

  # 二进制按自身真实路径解析 assets/，实测从任意工作目录、经软链接启动都能
  # 找到资源，所以 /usr/bin 直接放软链接
  ln -s "/opt/${pkgname}/BongoCat" "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${app_root}/assets/bongocat.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_pkgname}.png"

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/${_pkgname}.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Version=1.0
Name=BongoCat
Comment=Interactive desktop pet cat that reacts to keyboard and mouse input
Exec=${_pkgname}
Icon=${_pkgname}
Terminal=false
StartupNotify=false
StartupWMClass=BongoCat
Categories=Game;
Keywords=bongo;cat;desktop;pet;live2d;
DESKTOP
}
