# Maintainer: mithereal <https://github.com>
pkgname=remote-code-server-setup
pkgver=0.1.0
pkgrel=3
pkgdesc="Isolated code-server, Cloudflare Tunnel & rootless PostGIS stack with GTK4 dashboard and Cinnamon/KDE/GNOME applets"
arch=('any')
url="https://https://github.commithereal/remote-code-server-setup"
license=('MIT')
depends=(
  'bash'
  'code-server'
  'cloudflared'
  'podman'
  'python'
  'python-gobject'
  'gtk4'
  'libadwaita'
  'python-cairo'
  'sudo'
)
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6dc9c774f614e917932afdfc77797e6f6e2fe49412ee384ddede7e64bbf575a5')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  local sharedir="${pkgdir}/usr/share/${pkgname}"
  install -dm755 "${sharedir}" "${pkgdir}/usr/bin"

  install -Dm755 install-core.sh "${sharedir}/install-core.sh"
  install -Dm755 installer-ui.py "${sharedir}/installer-ui.py"
  install -Dm755 uninstall.sh "${sharedir}/uninstall.sh"

  cp -a bin applet plasmoid gnome-extension extensions "${sharedir}/"
  chmod 755 "${sharedir}/bin/vscode-tunnel-toggle"

  cat << 'WRAPPER' > "${pkgdir}/usr/bin/vscode-stack-setup"
#!/usr/bin/env bash
export VSCODE_STACK_SHARE="/usr/share/remote-code-server-setup"
exec /usr/share/remote-code-server-setup/install-core.sh --strict "$@"
WRAPPER
  chmod 755 "${pkgdir}/usr/bin/vscode-stack-setup"

  install -Dm755 uninstall.sh "${pkgdir}/usr/bin/vscode-stack-uninstall"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
