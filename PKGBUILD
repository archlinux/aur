# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=prometheus-node-exporter-collectors-git
pkgver=r252.7ce4dfc
pkgrel=1
pkgdesc="Textfile collector scripts for the Prometheus node exporter"
arch=('any')
url="https://github.com/prometheus-community/node-exporter-textfile-collector-scripts"
license=('Apache-2.0')
depends=('bash')
makedepends=('git')
optdepends=('ipmitool: ipmitool collector'
            'lvm2: lvm-prom-collector'
            'moreutils: sponge, to write the metrics file atomically'
            'nvme-cli: nvme_metrics.py'
            'pacman-contrib: pending updates in pacman.sh'
            'prometheus-node-exporter: serve the collected metrics'
            'python: Python collectors'
            'python-prometheus_client: Python collectors'
            'smartmontools: smartmon.sh and smartmon.py')
provides=('prometheus-node-exporter-collectors')
conflicts=('prometheus-node-exporter-collectors')
source=("${pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname}"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

package() {
  cd "${pkgname}"
  local f
  install -d "${pkgdir}/usr/share/prometheus-node-exporter-collectors"
  for f in *; do
    # Skip the documentation, the test data and the apt and yum collectors.
    case "$f" in
      *.md | LICENSE | mock | apt_info.py | yum.sh) continue ;;
    esac
    [[ -f "$f" ]] || continue
    install -m755 "$f" "${pkgdir}/usr/share/prometheus-node-exporter-collectors/$f"
  done
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/prometheus-node-exporter-collectors/"
}
