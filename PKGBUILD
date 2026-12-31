# Maintainer: luosoy <luosoy@localhost>
#
# 打包对象：
#   1) pujx233/wecom-linux 发布的官方 deb
#      （企业微信 5.0.13.8035-8~rc12，内置私有 Wine 11.20）
#   2) 修复版 Wine 11.20 模块（已编译好的私有 Wine，直接覆盖 deb 内同名文件）
#      - winex11.so：C 版进程内取屏（Portal ScreenCast + PipeWire 编入 so）、
#        最小化到状态栏单击还原/缩小、拒绝授权 1 秒快速重试、托盘 XEmbed/SNI 双后端、
#        托盘唤回窗口置顶（WM_STATE 恢复 NormalState 时补发 _NET_ACTIVE_WINDOW）
#      - win32u.so：托盘回调 cursor scope / menu_owner 焦点链路
#      - explorer.exe（x86_64 / i386）：托盘右键走 WM_WINE_NOTIFYICON，托盘窗口 NOACTIVATE
#      - combase.dll（x86_64 / i386）：STA 在同步 SendMessage 回调中延迟释放跨进程代理，
#        修复 WeMail.exe <-> WXWorkWeb.exe 销毁子窗口时的 ABBA 死锁
#      - wineserver：driver-only 硬件消息查询不再被阻塞兄弟线程置 got_one，
#        修复共享 thread_input 的 QS_HARDWARE 忙等活锁；get_nls_dir() 优先查找
#        与可执行文件同包安装的 wine/share/wine/nls，避免卸载系统 wine 后
#        wineserver 报 failed to load l_intl.nls 而无法启动
# 性质：deb -> pacman 包的重打包 + 修复文件覆盖 + launch.sh 注入一处取屏开关，
#       不编译任何源码，不改 prefix；无需 LD_PRELOAD hook 或包装脚本。
#

pkgname=com.qq.wecom.spark
pkgver=5.0.13.8035_8rc12
pkgrel=10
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

# 预编译修复文件单独打成 tar.gz 上传；makepkg 自动解包到 $srcdir：
#   winex11.so / win32u.so / explorer-x86_64.exe / explorer-i386.exe /
#   combase-x86_64.dll / combase-i386.dll / wineserver
# C 版取屏已编入 so，不再需要 LD_PRELOAD 的 wecom-x11-hook.so。
_sotar='wecom-fix-so.tar.gz'
_winex11so='winex11.so'
_win32uso='win32u.so'
_explorer64='explorer-x86_64.exe'
_explorer32='explorer-i386.exe'
_combase64='combase-x86_64.dll'
_combase32='combase-i386.dll'
_wineserver='wineserver'

# 聊天窗口点击附件 -> 宿主机默认程序（winebrowser -> xdg-open）的扩展名关联
_nativereg='native-file-open.reg'
# 让上面的 reg 真正生效：deb 只把 reg 放进 configs/ 但从不在启动时导入。
# 这是一份 -8 原版 configure-prefix.py 的最小改动版，加入 native reg 的幂等导入
# （首次或 reg 变更时 wine reg import，sha 记入 stamp，避免每次重复导入）。
_configure='configure-prefix.py'

# 依赖：按要求不声明。deb 的 Depends/Recommends 未映射到 pacman，
# 安装时 pacman 不会检查也不会自动拉库，运行所需库需自行保证。
depends=()
optdepends=()

provides=('wecom')
conflicts=('wecom' 'wecom-bin' 'wecom-linux')
keywords=("wecom" "企业微信" "wxwork" "weixin.work" "wechat-work" "weixin")

source_x86_64=(
  "https://github.com/pujx233/wecom-linux/releases/download/v${_urlver}/${_debname}"
  "https://gitee.com/luosoy/wecom-archlinux/raw/master/build/wecom-fix-so.tar.gz"
  "${_nativereg}"
  "${_configure}"
)
sha256sums_x86_64=(
  'ddab69636a81872fe89a072f3b0ca1c812297b07965b4cd7ff8c2a1a1d864224'
  'e11a0a9b64244c01328a83423bea2a50f30ff8ec9bd14abdf6a29ff3cf1d981f'
  '52f58186db615bf1a0c4ac4954d3dbfb3c61d35801c36910eb91c124f17b2d43'
  '1e4e51434492bd8e2582ec2d91e11aae0f2b023e627d46c2db9765ab12a97b4e'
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

  # 让 reg 在启动时真正导入：deb 原版 configure-prefix.py 只处理字体/DPI，
  # 从不 import native-file-open.reg。用加了幂等导入逻辑的版本覆盖。
  msg2 '安装带 native reg 启动时导入的 configure-prefix.py…'
  local configure_dst="${pkgdir}${_appdir}/configure-prefix.py"
  [[ -f ${configure_dst} ]] || error 'deb 内未找到 configure-prefix.py，上游路径已变化'
  install -m755 "${srcdir}/${_configure}" "${configure_dst}"

  # ---- C 版取屏 + 状态栏修复：覆盖私有 Wine 的 winex11.drv ----
  # deb 内的 winex11.so 在 Wayland 下读整屏全黑，且单击任务栏无法还原/缩小；
  # 用打过累计补丁（含状态栏修复）并编入 C 版进程内取帧的 so 直接覆盖。
  # 目标与运行时一致：wine/lib/wine/x86_64-unix/winex11.so
  msg2 '安装 C 版取屏 + 状态栏修复版 winex11.so…'
  local winex11_dst="${pkgdir}${_appdir}/wine/lib/wine/x86_64-unix/winex11.so"
  if [[ ! -f ${winex11_dst} ]]; then
    error 'deb 内未找到 winex11.so，上游路径已变化，请检查'
  fi
  install -m755 "${srcdir}/${_winex11so}" "${winex11_dst}"

  # ---- 托盘菜单/焦点链路：覆盖 win32u.so 与 explorer.exe ----
  # win32u.so 增加 tray callback 的 cursor scope / menu_owner 焦点特例；
  # explorer.exe 托盘右键统一走 WM_WINE_NOTIFYICON，托盘窗口 WS_EX_NOACTIVATE。
  msg2 '安装托盘菜单/焦点链路版 win32u.so 与 explorer.exe…'
  local win32u_dst="${pkgdir}${_appdir}/wine/lib/wine/x86_64-unix/win32u.so"
  [[ -f ${win32u_dst} ]] || error 'deb 内未找到 win32u.so，上游路径已变化，请检查'
  install -m755 "${srcdir}/${_win32uso}" "${win32u_dst}"

  local explorer64="${pkgdir}${_appdir}/wine/lib/wine/x86_64-windows/explorer.exe"
  local explorer32="${pkgdir}${_appdir}/wine/lib/wine/i386-windows/explorer.exe"
  [[ -f ${explorer64} && -f ${explorer32} ]] || error 'deb 内未找到 explorer.exe，上游路径已变化，请检查'
  install -m755 "${srcdir}/${_explorer64}" "${explorer64}"
  install -m755 "${srcdir}/${_explorer32}" "${explorer32}"
  # 同步 template 中的 explorer.exe（deb 内与 wine 目录为硬链接，install 后需分别覆盖）
  install -m755 "${srcdir}/${_explorer64}" "${pkgdir}${_appdir}/template/drive_c/windows/explorer.exe"
  install -m755 "${srcdir}/${_explorer64}" "${pkgdir}${_appdir}/template/drive_c/windows/system32/explorer.exe"
  install -m755 "${srcdir}/${_explorer32}" "${pkgdir}${_appdir}/template/drive_c/windows/syswow64/explorer.exe"

  # ---- WeMail/WXWorkWeb 跨进程 COM 死锁 + wineserver 硬件消息活锁 ----
  msg2 '安装 combase.dll（双架构）与 wineserver…'
  local combase64="${pkgdir}${_appdir}/wine/lib/wine/x86_64-windows/combase.dll"
  local combase32="${pkgdir}${_appdir}/wine/lib/wine/i386-windows/combase.dll"
  [[ -f ${combase64} && -f ${combase32} ]] || error 'deb 内未找到 combase.dll，上游路径已变化，请检查'
  install -m755 "${srcdir}/${_combase64}" "${combase64}"
  install -m755 "${srcdir}/${_combase32}" "${combase32}"
  # 同步 template 中的 combase.dll（deb 内与 wine 目录为硬链接，install 后需分别覆盖）
  install -m755 "${srcdir}/${_combase64}" "${pkgdir}${_appdir}/template/drive_c/windows/system32/combase.dll"
  install -m755 "${srcdir}/${_combase32}" "${pkgdir}${_appdir}/template/drive_c/windows/syswow64/combase.dll"

  local wineserver_dst="${pkgdir}${_appdir}/wine/bin/wineserver"
  [[ -f ${wineserver_dst} ]] || error 'deb 内未找到 wineserver，上游路径已变化，请检查'
  install -m755 "${srcdir}/${_wineserver}" "${wineserver_dst}"

  # ---- 开启 C 版取屏：只需 launch.sh 里一行开关 ----
  # 新 so 的 get_desktop_image() 以 WINE_X11_SCREENCAST 非空为启用条件；
  # -8 官方无此变量。直接在 launch.sh 顶部注入 export，无需包装脚本/rollback。
  msg2 '注入 C 版取屏开关…'
  local launcher="${pkgdir}${_appdir}/launch.sh"
  # 留一份未改动副本，回滚时 `cp launch.sh.orig-winefix launch.sh` 即可
  install -m755 "${launcher}" "${launcher}.orig-winefix"
  if ! grep -q 'WINE_X11_SCREENCAST' "${launcher}"; then
    sed -i '/^set -euo pipefail$/a export WINE_X11_SCREENCAST=1' "${launcher}"
  fi
  # 校验：开关已注入且官方 exec 行未被破坏
  grep -q '^export WINE_X11_SCREENCAST=1$' "${launcher}" || \
    error 'launch.sh 注入失败：未找到 set -euo pipefail，上游脚本结构已变化'
  grep -q 'exec bash "\$root/template/wecom-compat/scripts/launch-wecom\.sh"' "${launcher}" || \
    error 'launch.sh 官方 exec 行缺失，请检查上游脚本结构'
}
