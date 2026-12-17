# Maintainer: luosoy <luosoy@localhost>
#
# 打包对象：
#   1) pujx233/wecom-linux 发布的官方 deb
#      （企业微信 5.0.13.8035-8~rc12，内置私有 Wine 11.20）
#   2) 本项目 wecom-x11-hook（屏幕共享黑屏修复，直接用已编译好的 wecom-x11-hook.so）
#   3) 状态栏修复版 winex11.so（已编译好的私有 Wine winex11.drv，直接覆盖 deb 内的同名文件）
# 性质：deb -> pacman 包的重打包 + hook 注入 + 修复 so 覆盖，不编译任何源码，不改 prefix。
#

pkgname=com.qq.wecom.spark
pkgver=5.0.13.8035_8rc12
pkgrel=6
pkgdesc='企业微信 5.0.13.8035，内置私有 Wine 11.20 的 Linux amd64 适配版|weixin.work|wxwork|linux 企业微信，好用如原生应用'
arch=('x86_64')
url='https://github.com/pujx233/wecom-linux'
license=('custom:wecom')
# 2.7 GiB 预制前缀 + PE/CEF 资源，strip 会破坏 Wine 与升级包，务必关掉
options=('!strip' '!debug' '!lto' '!emptydirs')

_debver='5.0.13.8035-8.rc12'
_urlver='5.0.13.8035-8-rc12'
_debname="com.qq.wecom.spark_${_debver}_amd64.deb"
_appdir="/opt/apps/${pkgname}/files"

# 两个预编译修复 so 合并成一个 tar.gz 上传；makepkg 自动解包到 $srcdir：
#   wecom-x11-hook.so —— 屏幕共享黑屏修复 hook（本项目预编译产物）
#   winex11.so        —— 状态栏单击还原/缩小修复（私有 Wine 11.20 winex11.drv）
_sotar='wecom-fix-so.tar.gz'
_hookso='wecom-x11-hook.so'
_winex11so='winex11.so'

# hook 的启动/回退脚本
_hooklauncher='launch-wecom-x11hook.sh'
_hookrollback='rollback.sh'

# 聊天窗口点击附件 -> 宿主机默认程序（winebrowser -> xdg-open）的扩展名关联
_nativereg='native-file-open.reg'

# 依赖：按要求不声明。deb 的 Depends/Recommends 未映射到 pacman，
# 安装时 pacman 不会检查也不会自动拉库，运行所需库需自行保证。
depends=()
optdepends=()

provides=('wecom')
conflicts=('wecom' 'wecom-bin' 'wecom-linux')
keywords=("wecom" "企业微信" "wxwork" "weixin.work" "wechat-work" "weixin")

source_x86_64=(
  "https://github.com/pujx233/wecom-linux/releases/download/v${_urlver}/${_debname}"
  "${_sotar}"
  "${_hooklauncher}"
  "${_hookrollback}"
  "${_nativereg}"
)
sha256sums_x86_64=(
  'ddab69636a81872fe89a072f3b0ca1c812297b07965b4cd7ff8c2a1a1d864224'
  '7fe796f596796f073e87f31ec4d8421371a657b792d1ddf72a96b685c6100ea4'
  'ee822881b91a118194c159fc20a3997dafd9c3c3c6d3c70e130fa401bd168168'
  '6ef90c241d643646b3500ed377568aa74f407b527d9a1c2b5639ba82385bd846'
  '52f58186db615bf1a0c4ac4954d3dbfb3c61d35801c36910eb91c124f17b2d43'
)

package() {
  # makepkg 自己会先把 .deb 当 ar 归档解开，srcdir 里就有 data.tar.xz；
  # 若用 --noextract 或换实现，则这里直接从 deb 中取出。
  local data="${srcdir}/data.tar.xz"
  [[ -f ${data} ]] || bsdtar -xf "${srcdir}/${_debname}" -C "${srcdir}" data.tar.xz

  msg2 '释放 data.tar.xz 到 $pkgdir…'
  # -m 不恢复时间戳（不影响安装结果），--no-same-owner 避免 uid 还原失败
  # makepkg 在 LC_ALL=C 下跑函数，bsdtar 无法把 UTF-8 中文名（企业微信.lnk 等）
  # 转成 ASCII，会刷 "Can't translate pathname"；文件本身仍按原始字节落盘。
  # 强制 UTF-8 locale 让转换成功，顺带消掉这些噪声。
  LC_ALL=C.UTF-8 bsdtar -xf "${data}" -C "${pkgdir}" --no-same-owner -m

  # 目录权限：deb 里个别目录是 0750，pacman 下普通用户会读不到
  find "${pkgdir}/opt" "${pkgdir}/usr" -type d -exec chmod 755 {} +

  msg2 '修正可执行位…'
  find "${pkgdir}${_appdir}" -maxdepth 1 -name '*.sh' -exec chmod 755 {} +
  find "${pkgdir}${_appdir}" -maxdepth 1 -name '*.py' -exec chmod 755 {} +
  chmod 755 "${pkgdir}${_appdir}/wine/bin/"*
  # template 下的辅助脚本同样需要可执行
  find "${pkgdir}${_appdir}/template" -type f \( -name '*.sh' -o -name '*.py' \) -exec chmod 755 {} +

  # 不提供 /usr/bin 入口：deb 里本来没有，启动只走桌面图标

  # ---- 删除 Windows 快捷方式 ----
  # template 里的 .lnk 是 Windows 开始菜单/桌面快捷方式，Linux 下没有任何用途；
  # 而且中文名会让 makepkg 打包阶段的 LANG=C bsdtar 报
  # "Can't translate pathname ... to UTF-8"（pax 头写成 hdrcharset=BINARY）。
  # 一并清掉因此变空的快捷方式目录，再补回结构上仍需要的空目录。
  local dc="${pkgdir}${_appdir}/template/drive_c"
  find "${dc}" -type f -name '*.lnk' -delete
  find "${dc}/ProgramData/Microsoft/Windows/Start Menu" -depth -type d -empty -delete
  find "${dc}/users/Public/Desktop" -depth -type d -empty -delete
  install -d -m755 \
    "${dc}/ProgramData/Microsoft/Windows/Start Menu/Programs" \
    "${dc}/users/Public/Desktop"

  # 许可证
  install -Dm644 "${pkgdir}/usr/share/doc/${pkgname}/copyright" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # ---- 聊天窗口附件 -> 宿主机默认程序 ----
  # deb 自带的 native-spreadsheet-open.reg 只覆盖 .xls/.xlsx，而且没有任何自动
  # 导入逻辑；这里换成覆盖 doc/docx/dot*/xls/xlsx/xlsm/xlsb/xlt*/csv/tsv/txt/
  # ppt*/pps* 的完整版，引导 winebrowser.exe -> xdg-open -> 默认应用。
  msg2 '安装原生打开关联…'
  local cfg="${pkgdir}${_appdir}/template/wecom-compat/configs"
  install -m644 "${srcdir}/${_nativereg}" "${cfg}/${_nativereg}"
  rm -f "${cfg}/native-spreadsheet-open.reg"

  # ---- 屏幕共享黑屏修复 hook ----
  msg2 '安装 x11hook…'
  install -d "${pkgdir}${_appdir}/x11hook"
  install -m755 "${srcdir}/${_hookso}" "${pkgdir}${_appdir}/x11hook/"
  install -m755 "${srcdir}/${_hooklauncher}" "${pkgdir}${_appdir}/x11hook/"
  install -m755 "${srcdir}/${_hookrollback}" "${pkgdir}${_appdir}/x11hook/"

  # ---- 状态栏修复：覆盖私有 Wine 的 winex11.drv ----
  # deb 内的 winex11.so 单击任务栏无法还原/缩小；用打过累计补丁的修复版直接覆盖。
  # 目标与运行时一致：wine/lib/wine/x86_64-unix/winex11.so
  msg2 '安装状态栏修复版 winex11.so…'
  local winex11_dst="${pkgdir}${_appdir}/wine/lib/wine/x86_64-unix/winex11.so"
  if [[ ! -f ${winex11_dst} ]]; then
    error 'deb 内未找到 winex11.so，上游路径已变化，请检查'
  fi
  install -m755 "${srcdir}/${_winex11so}" "${winex11_dst}"

  msg2 '注入 hook 到 launch.sh…'
  # 唯一改动：末尾 exec 从官方 launch-wecom.sh 换成 x11hook 包装脚本
  local launcher="${pkgdir}${_appdir}/launch.sh"
  # 留一份未改动副本，供 x11hook/rollback.sh 回退（pacman 包里没有 .bak）
  install -m755 "${launcher}" "${pkgdir}${_appdir}/x11hook/launch.sh.orig"
  sed -i \
    -e 's|exec bash "\$root/template/wecom-compat/scripts/launch-wecom\.sh"|exec bash "$root/x11hook/launch-wecom-x11hook.sh"|' \
    "${launcher}"

  if ! grep -q 'x11hook/launch-wecom-x11hook.sh' "${launcher}"; then
    error 'launch.sh 注入失败：上游脚本结构已变化，请检查 exec 行'
  fi
  # 防止重复注入（幂等）
  [[ $(grep -c 'launch-wecom' "${launcher}") -eq 1 ]] || error 'launch.sh 出现多处 launch-wecom 调用'
}
