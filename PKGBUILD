# Maintainer: lingdianshiren <ldsrwu@foxmail.com>
# Zotero PDF2zh 服务端(上游 GitHub Release 的 server.zip,系统 Python 依赖)。
#
# 与 AUR 现有 zotero-pdf2zh 的区别:
# - 源用 Release 资产 server.zip(只含 server/,约 330KB),不用 9MB 的 tag 源码包;
# - 服务端依赖直接使用 Arch 官方 Python 包(python-flask/python-pymupdf 等),
#   不再在首次启动时用 uv 联网创建常驻的 server-venv;
# - 首次翻译时的 pdf2zh/pdf2zh_next 翻译环境仍由上游代码用 uv 创建。
#
# 安装路径、systemd unit、服务用户与数据目录 /var/lib/zotero-pdf2zh 均沿用
# zotero-pdf2zh,以便与 AUR 现有包平滑替换且保留已有配置/翻译环境。
# 上游服务端用 __file__ 定位根目录并把 config/、translated/、翻译环境都写在
# 源码目录下,而 /usr/lib 只读,所以启动时把代码同步到可写的 /var/lib 再运行
# (详见 runtime-sync 里的注释)。

pkgname=zotero-pdf2zh-system
_pkgname=zotero-pdf2zh
pkgver=4.3.5
pkgrel=1
pkgdesc="Local translation server for the Zotero PDF2zh plugin (release zip, system Python deps)"
arch=('any')
url="https://github.com/guaguastandup/zotero-pdf2zh"
license=('AGPL-3.0-or-later')
depends=(
  'python'
  'python-flask'
  'python-toml'
  'python-pypdf'
  'python-pymupdf'
  'python-packaging'
  'python-psutil'
  'uv'
  'rsync'
  'util-linux'
)
optdepends=('conda: 改用 conda 而不是 uv 创建翻译环境')
provides=("$_pkgname")
conflicts=("$_pkgname")
install="$pkgname.install"
source=(
  "$pkgname-$pkgver.zip::https://github.com/guaguastandup/zotero-pdf2zh/releases/download/v$pkgver/server.zip"
  "$_pkgname.service"
  "$_pkgname.sysusers"
  "$_pkgname.tmpfiles"
  'runtime-sync'
  "$_pkgname"
  'LICENSE'
)
sha256sums=('a2cbab1bc9f1b78e2cda9ccacf38a5d94a989dd7ec902070722949f276695e2e'
            '610de18d9179a91db75bfdbcd0a6e514eac73248aa539ddc2ee9a654850c95d8'
            '8e7c4f78c646faa853089c36af1d3b3c7c2e47b31c31b6f8ea211045f62bc69f'
            '1e244726ae9f6f3aa64c286de5b1a77b824d5a54e76c330597aaf44daace5d3d'
            '44df2259cf0bd14b1613ae4c8922d1b386ffb80f3e5708f3d965582eaf5585de'
            '3b280f1307135e56dae3f197c274dc7c28e5c9f38bae03c421865955cac2e886'
            '76a97c878c9c7a8321bb395c2b44d3fe2f8d81314d219b20138ed0e2dddd5182')

prepare() {
  cd "$srcdir/server"

  # systemd 启动时 stdout 不是终端;而 server.py 会无条件联网拉取仓库通知
  # (notice.json,gitee/github 两个源各 8 秒超时,实测开机启动因此多等 20 秒)。
  # 仓库通知对后台服务没有意义,这里只在交互式运行时保留,避免服务启动被网络拖住。
  sed -i \
    's|^\([[:space:]]*\)fetch_and_show_notices(__version__, args\.update_source)$|\1if sys.stdout.isatty():\n\1    fetch_and_show_notices(__version__, args.update_source)|' \
    server.py
  if ! grep -q '^[[:space:]]*if sys.stdout.isatty():$' server.py; then
    printf 'error: server.py 的启动流程已变化,prepare() 中的通知补丁需要更新\n' >&2
    return 1
  fi

  # systemd 下没有终端,execute.py 会按 80 列给 pdf2zh_next 建 PTY。rich 在 79 列
  # 下会把主进度条截断成 "translate 100/…",进度解析正则拿不到总数,网页端就会
  # 一直显示 0%,直到结束才跳到 100%。把无终端时的默认宽度调大(有终端时仍用
  # 实际终端宽度,不影响交互式运行)。
  sed -i \
    's|^def _detect_terminal_size(default_cols=80, default_rows=24):|def _detect_terminal_size(default_cols=200, default_rows=24):|' \
    utils/execute.py
  if ! grep -q '^def _detect_terminal_size(default_cols=200,' utils/execute.py; then
    printf 'error: execute.py 的终端宽度逻辑已变化,prepare() 中的终端宽度补丁需要更新\n' >&2
    return 1
  fi
}

package() {
  cd "$srcdir/server"

  # 只安装服务端,不安装上游桌面启动器/更新脚本等非 systemd 部署文件
  local _appdir="$pkgdir/usr/lib/$_pkgname"
  install -d "$_appdir"
  cp -a . "$_appdir/"
  rm -rf "$_appdir"/{tests,warmup,logs,translated}
  rm -f "$_appdir"/README-*.pdf
  rm -f "$_appdir"/config/{config.json,config.toml,venv.json,package_update_state.json,.pdf2zh-install.lock}
  find "$_appdir" \( -name '.DS_Store' -o -name '__pycache__' -o -name '*.pyc' \) -exec rm -rf {} +

  install -Dm755 "$srcdir/runtime-sync" "$_appdir/runtime-sync"
  install -Dm755 "$srcdir/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$srcdir/$_pkgname.service" "$pkgdir/usr/lib/systemd/system/$_pkgname.service"
  install -Dm644 "$srcdir/$_pkgname.sysusers" "$pkgdir/usr/lib/sysusers.d/$_pkgname.conf"
  install -Dm644 "$srcdir/$_pkgname.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/$_pkgname.conf"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
