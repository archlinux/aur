# Maintainer: Your Name <your.email@example.com>
# 把上面的名字和邮箱改成你自己的，再提交到 AUR。

pkgname=scilab-official-bin
pkgver=2027.0.0
pkgrel=1
pkgdesc='Scientific software package for numerical computations (official prebuilt binary, full GUI)'
arch=('x86_64')
url='https://www.scilab.org'
license=('GPL-2.0-only' 'CECILL-2.1' 'BSD-3-Clause')
depends=(
  'bash'
  'gcc-libs'
  'glibc'
  'libarchive'
  'libxslt'
  'arpack'
  'pcre2'
  'fftw'
  'openssl-1.1'
  'fmt'
  'hicolor-icon-theme'
)
optdepends=('xdg-utils: open .sci/.sce files from file managers')
provides=('scilab')
conflicts=('scilab')
options=('!strip')
source=("https://www.scilab.org/download/${pkgver}/scilab-${pkgver}.bin.x86_64-linux-gnu.tar.xz")
sha256sums=('00fdc3068febee9fffe35f5460b49615dd511fc7a900d3ab7e65abf80227d586')

build() {
  # 官方二进制无需编译
  :
}

package() {
  local _src="${srcdir}/scilab-${pkgver}"

  # 官方 tarball 是"自包含前缀"布局：bin/ lib/ share/ thirdparty/。
  # bin/scilab 脚本会顺着 /usr/bin 的 symlink 找到真实位置，
  # 再按 ../thirdparty 和 ../share/scilab 推断 SCIBINARYBASE。
  # 因此整体装到 /opt/scilab，而不是拆分到 /usr/share /usr/lib。
  install -dm755 "${pkgdir}/opt"
  # fakeroot 下不能保留文件所有权，用 --no-preserve=ownership 避免 chown 失败
  cp -a --no-preserve=ownership "${_src}" "${pkgdir}/opt/scilab"

  # 命令行入口：软链接到 /opt/scilab/bin，脚本自己解析真实路径
  install -dm755 "${pkgdir}/usr/bin"
  local _bin
  for _bin in scilab scilab-cli scilab-adv-cli scinotes xcos modelicac modelicat XML2Modelica; do
    ln -s "/opt/scilab/bin/${_bin}" "${pkgdir}/usr/bin/${_bin}"
  done

  # 桌面集成：这些目录必须放到系统路径才会被扫描到
  install -dm755 "${pkgdir}/usr/share/applications"
  install -m644 "${_src}"/share/applications/*.desktop -t "${pkgdir}/usr/share/applications/"

  install -dm755 "${pkgdir}/usr/share/icons"
  cp -a --no-preserve=ownership "${_src}/share/icons/hicolor" "${pkgdir}/usr/share/icons/"

  install -dm755 "${pkgdir}/usr/share/mime/packages"
  install -m644 "${_src}/share/mime/packages/scilab.xml" "${pkgdir}/usr/share/mime/packages/"

  # 许可证文件
  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  install -m644 "${_src}"/COPYING "${_src}"/ACKNOWLEDGEMENTS -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
