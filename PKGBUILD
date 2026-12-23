# Maintainer: Moriarty1024 <moriarty1998@163.com>
# 上传 AUR 前请替换上面的名字和邮箱。

pkgname=salome-bin
pkgver=9.16.0
pkgrel=2
pkgdesc='Open-source platform for numerical simulation (official prebuilt Linux Universal binary)'
arch=('x86_64')
url='https://www.salome-platform.org/'
license=('LGPL-2.1-or-later' 'GPL-3.0-only')
depends=(
  'bash'
  'gcc-libs'
  'glibc>=2.28'
  'hicolor-icon-theme'
  'libglvnd'
  'mesa'
  'net-tools'
)
optdepends=(
  'xdg-utils: open module documentation via salome doc'
)
provides=('salome')
conflicts=('salome')
options=('!strip' '!debug' '!libtool' '!staticlibs')

# 上游 files.salome-platform.org 同时校验 User-Agent 和 Referer，否则返回 403。
# makepkg 按空格拆分 DLAGENTS，因此 URL 参数不能带引号。
DLAGENTS=('https::/usr/bin/curl -fLC - --retry 3 --retry-delay 3 -A Mozilla/5.0 -e https://www.salome-platform.org/?page_id=2430 -o %o %u')

source=("https://files.salome-platform.org/Salome/Salome${pkgver}/SALOME-${pkgver}-el8-x86_64.tar.gz")
sha256sums=('9f7a210daa5e1e6e712b419606e71a0c4d57641fed58cea6a6e346c117a31df3')

build() {
  # 官方预编译二进制无需编译
  :
}

package() {
  local _src="${srcdir}/SALOME-${pkgver}"

  # 官方 tarball 是自包含前缀布局（BINARIES-CO8/ ...），run_salome.sh 通过
  # readlink -f "$0" 解析真实安装目录，因此整体装到 /opt/salome，不拆分到 /usr。
  install -dm755 "${pkgdir}/opt"
  cp -a --no-preserve=ownership "${_src}" "${pkgdir}/opt/salome"

  # 上游 run_salome.sh 权限为 0700，软链到 /usr/bin/salome 后普通用户无法执行
  chmod 755 "${pkgdir}/opt/salome"/*.sh "${pkgdir}/opt/salome/salome" "${pkgdir}/opt/salome/mesa_salome"

  # 命令入口：/usr/bin/salome 软链到 run_salome.sh（它会用内置 Python 启动 salome）
  install -dm755 "${pkgdir}/usr/bin"
  ln -s /opt/salome/run_salome.sh "${pkgdir}/usr/bin/salome"
  ln -s /opt/salome/run_salome.sh "${pkgdir}/usr/bin/run_salome.sh"
  cat > "${pkgdir}/usr/bin/salome-mesa" <<'EOF'
#!/bin/sh
exec /opt/salome/run_salome.sh --mesa "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/salome-mesa"

  install -dm755 "${pkgdir}/usr/share/applications"
  install -m644 "${startdir}/salome.desktop" "${pkgdir}/usr/share/applications/salome.desktop"

  install -dm755 "${pkgdir}/usr/share/icons/hicolor/scalable/apps"
  install -m644 "${startdir}/salome.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/salome.svg"

  install -dm755 "${pkgdir}/usr/share/doc/${pkgname}"
  install -m644 "${_src}/README" "${_src}/SALOME_9_16_0_Release_Notes.pdf" \
    -t "${pkgdir}/usr/share/doc/${pkgname}/"

  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  install -m644 "${startdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
