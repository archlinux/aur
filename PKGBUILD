# Maintainer: crimist <aur at crim dot ist>

pkgname=beszel-agent-bin
pkgver=0.22.0
pkgrel=1
pkgdesc="Beszel monitoring agent"
arch=('x86_64' 'aarch64' 'armv7h' 'armv6h' 'mips64' 'riscv64')
url="https://github.com/henrygd/beszel"
license=('MIT')
depends_x86_64=('glibc')
optdepends=(
  'rocm-smi-lib: AMD GPU metrics via rocm-smi'
  'intel-gpu-tools: Intel i915 driver GPU metrics via intel_gpu_top'
  'smartmontools: SMART metrics via smartctl'
  'nvtop: Generic and Intel xe driver GPU metrics via nvtop'
  'zfs-utils: ZFS pool and dataset metrics'
  'pacman-contrib: Pending package update counts via checkupdates')
provides=("beszel-agent=$pkgver")
conflicts=('beszel-agent')
backup=('etc/beszel-agent.conf')
source=(
  'beszel-agent.service'
  'beszel-agent.sysusers'
  'beszel-agent.conf.example'
)
sha256sums=('4fbe92f62dbc1832371d69abd522ab609cb45c62a18ff48331cec60823fb3dda'
            '36386e355041676f72e55052ed02be90b1c307bfb5be9497b3e32d44e2982fac'
            '6e992c72a857fe49f562a6dc58a6b6c62d991bf122b43b80ae1c5ae6636ae7ce')
sha256sums_x86_64=('e171e5d50c41ba64f55e8811477c57557f587e7c82e0982af4287667e077566d')
sha256sums_aarch64=('1b2a51bd255c8fc24bcecec6d6ca0895831a6255cb26cfb98f0d38d941a317cf')
sha256sums_armv7h=('84a093daf971aef0e67447bb0833b32a05d0caf44c9e3207942df4dd2e84c2f8')
sha256sums_armv6h=('84a093daf971aef0e67447bb0833b32a05d0caf44c9e3207942df4dd2e84c2f8')
sha256sums_mips64=('b0fedf7ffe59376dcb8b795a1437ee222eb8a3c2c959602dc72cedadeb41e777')
sha256sums_riscv64=('231581cac004534cd3278c8f22f197e06137d8dbd15935c990a4c85c1e13ca48')

source_x86_64=("beszel-agent_linux_amd64_glibc-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/beszel-agent_linux_amd64_glibc.tar.gz")
source_aarch64=("beszel-agent_linux_arm64-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/beszel-agent_linux_arm64.tar.gz")
source_armv7h=("beszel-agent_linux_arm-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/beszel-agent_linux_arm.tar.gz")
source_armv6h=("${source_armv7h[@]}")
source_mips64=("beszel-agent_linux_mips64-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/beszel-agent_linux_mips64.tar.gz")
source_riscv64=("beszel-agent_linux_riscv64-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/beszel-agent_linux_riscv64.tar.gz")

package() {
  install -Dm755 beszel-agent "$pkgdir/opt/beszel-agent/beszel-agent"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 readme.md "$pkgdir/usr/share/doc/$pkgname/readme.md"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/beszel-agent/beszel-agent "$pkgdir/usr/bin/beszel-agent"

  install -Dm644 beszel-agent.service "$pkgdir/usr/lib/systemd/system/beszel-agent.service"

  install -Dm644 beszel-agent.sysusers "$pkgdir/usr/lib/sysusers.d/beszel-agent.conf"

  install -Dm640 beszel-agent.conf.example "$pkgdir/etc/beszel-agent.conf"
  install -Dm644 beszel-agent.conf.example "$pkgdir/usr/share/doc/${pkgname}/beszel-agent.conf.example"
}
