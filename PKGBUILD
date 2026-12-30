pkgname='agent-wechat-bin'
arch=('x86_64' 'aarch64')
url="https://github.com/thisnick/agent-wechat"
license=('MIT')
pkgver=4.18.0
pkgrel=1
pkgdesc="WeChat desktop client and local agent-wechat hub"
source_x86_64=("${url}/releases/download/v${pkgver}/AgentWechat-v${pkgver}-linux-x64.deb")
source_aarch64=("${url}/releases/download/v${pkgver}/AgentWechat-v${pkgver}-linux-arm64.deb")
sha256sums_x86_64=('SKIP')
sha256sums_aarch64=('SKIP')
depends=('webkit2gtk-4.1'
'libappindicator'
)
options=(!debug)

prepare() {
    tar xzf data.tar.gz
}

package() {
    cp -a usr ${pkgdir}/
}
