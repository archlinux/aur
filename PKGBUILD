# Maintainer: yeh-a <yeh-a@glodon.com>
pkgname=glink
_pkgname=yunshu
pkgver=2.3.2.26
pkgrel=1
pkgdesc="Glodon ZeroTrust client for Linux"
arch=('x86_64')
url="https://vpn.glodon.com/"
license=('GPL3')
depends=('glibc')
provides=('yunshu')
# 依据二进制实际调用的外部命令：ip（iproute2）、nmcli（networkmanager）
optdepends=('iproute2: TUN 设备地址与路由配置' 'networkmanager: 通过 nmcli 读取 DNS 配置')
install="${_pkgname}.install"
# 上游接口始终返回最新版本 RPM，升级后需同步更新 pkgver 与 sha512sums
source=("linux-centos-glink-client.rpm::https://upms.glodon.com/api/upms/iosEnterpriseDistribution/unAuth/downloadGLinkClientAboutPC?fileType=2")
sha512sums=('a9d7b4ed8a8e289ea63417dfd2ff8edb15a7c002988552143b7a68be17302ca9b4f53f1a89f8b793d0599a04138c1a7e7611f1c7db1a18812561caf9b4638fb4')
options=('!debug')

pkgver() {
  sed -n 's/^version=//p' "$srcdir/usr/local/share/${_pkgname}/version.ini" | head -n1
}

package() {
  cd "$srcdir"

  # rpm 的 cpio(xz) payload 由 makepkg 自动用 bsdtar 解到 $srcdir 根目录
  if [ ! -d "usr/local/share/${_pkgname}" ]; then
    echo "未找到 ${_pkgname} 目录，rpm 解包失败，请确认 bsdtar 可用" >&2
    return 1
  fi

  # 二进制内部路径写死为 /usr/local/share/yunshu，不可迁移
  install -dm 755 "${pkgdir}/usr/local/share/${_pkgname}"
  cp -a "usr/local/share/${_pkgname}/." "${pkgdir}/usr/local/share/${_pkgname}/"

  # 上游把数据文件也标成了 755
  chmod 755 "${pkgdir}/usr/local/share/${_pkgname}/yunshu"{,-daemon,-updater}
  chmod 755 "${pkgdir}/usr/local/share/${_pkgname}"/{service_ctl.sh,yunshu-daemon.sh}
  chmod 644 "${pkgdir}/usr/local/share/${_pkgname}"/{README,version.ini,private_ctl.conf,libtunnel.so}

  # 上游 stop 逻辑用 ps -ef | grep yunshu-daemon 匹配，会连 systemctl 进程一起 kill，
  # 导致 systemctl disable --now 被误杀；改为按进程名精确匹配
  sed -i "s|ps -ef.*\\\$2\\}'|pgrep -x yunshu-daemon|" \
    "${pkgdir}/usr/local/share/${_pkgname}/service_ctl.sh"

  install -dm 755 "${pkgdir}/usr/bin"
  ln -sf "/usr/local/share/${_pkgname}/yunshu" "${pkgdir}/usr/bin/yunshu"

  # updater 走 dpkg 逻辑在 Arch 上无效，只保留 daemon 单元
  install -Dm 644 "lib/systemd/system/yunshu-daemon.service" \
    "${pkgdir}/usr/lib/systemd/system/yunshu-daemon.service"

  # ExecStop 用 kill -9 停主进程，systemd 会记为 Result: signal 并标记服务 failed
  sed -i '/^\[Service\]/a SuccessExitStatus=SIGKILL' \
    "${pkgdir}/usr/lib/systemd/system/yunshu-daemon.service"

  # daemon 启动时异步下载企业根证书，由 ExecStartPost 同步到系统信任库（10s 超时）
  sed -i '/^\[Service\]/a ExecStartPost=/usr/local/share/yunshu/yunshu-cert-sync.sh 10' \
    "${pkgdir}/usr/lib/systemd/system/yunshu-daemon.service"

  # 该证书下载后不再变化，只需在 daemon 启动时同步一次（原理见脚本头部注释）
  install -Dm 755 /dev/stdin "${pkgdir}/usr/local/share/${_pkgname}/yunshu-cert-sync.sh" <<'EOF'
#!/bin/bash
# 把云枢 daemon 下载的企业根证书同步到 Arch 信任库
#
# daemon 写入的是 RHEL 路径，并调用 Arch 上不存在的 update-ca-certificates，
# 因此需转存到 p11-kit 的 trust-source 后执行 update-ca-trust。
# 参数为等待证书出现的秒数（证书在 daemon 启动时异步下载）。

set -euo pipefail

src=/etc/pki/ca-trust/source/anchors/BrizooRoot.crt
dst=/usr/share/ca-certificates/trust-source/anchors/BrizooRoot.crt
wait=${1:-0}

# 以结束标记判定写入完整（文件可能刚创建、内容未写完）
complete() {
  [ -f "$1" ] && grep -qx -- '-----END CERTIFICATE-----' "$1"
}

end=$((SECONDS + wait))
until complete "$src"; do
  # 超时未出现（未登录或下载失败）则跳过
  [ "$SECONDS" -lt "$end" ] || exit 0
  sleep 1
done

if [ -f "$dst" ] && cmp -s "$src" "$dst"; then
  exit 0
fi

install -Dm 644 "$src" "$dst"
update-ca-trust
EOF
}
