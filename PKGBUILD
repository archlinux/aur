# Maintainer: Matthew Sexton <matthew@asylumtech.com>

pkgname=tui-tools-suite
pkgver=1.0.0
pkgrel=1
pkgdesc="Meta-package and launcher wrapper for the tui-tools Linux sysadmin suite"
arch=('any')
url="https://github.com/tui-tools"
license=('0BSD')
groups=('tui-tools')
depends=(
  'bash'
  'tui-cert'
  'tui-containers'
  'tui-cron'
  'tui-disk'
  'tui-firewall'
  'tui-logs'
  'tui-network'
  'tui-samba'
  'tui-secure'
  'tui-snapper'
  'tui-ssh'
  'tui-systemd'
  'tui-tailscale'
  'tui-update'
  'tui-users'
)
optdepends=('fzf: interactive tool picker for tui -i')
source=('tui')
sha256sums=('fa0b030167245beab268a47fc3460f92fab9b8e373115945bb3a1d6f0b2724ad')

package() {
  install -Dm755 "$srcdir/tui" "$pkgdir/usr/bin/tui"
}
