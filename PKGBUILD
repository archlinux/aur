# Maintainer: Joidy App <https://github.com/Axel-DaMage/joidy>
pkgname=joidy
pkgver=2.6.0
_tag=${pkgver//_/-}
pkgrel=1
pkgdesc="Personal knowledge management with gamification"
arch=('any')
url="https://joidy-web.vercel.app"
license=('AGPL3')
depends=('docker' 'docker-compose' 'python' 'python-typer' 'python-httpx' 'python-jmespath')
makedepends=('python-build' 'python-installer' 'python-hatchling')
install=joidy.install
source=("https://github.com/Axel-DaMage/joidy/archive/v${_tag}.tar.gz"
        "joidy.install")
sha256sums=('7eabc08c595e92fe52b280dd348c84f79af9944b23856dc1480c9573e642e9f7' '06bb52685ba83d76def31afc9b906720833ec4119a87fe18ff7edd0e9b419f66')

build() {
  cd "${srcdir}/joidy-${_tag}/cli"
  python -m build --wheel --no-isolation
}

package() {
  cd "${srcdir}/joidy-${_tag}"
  # Install the agent-native Python CLI (/usr/bin/joidy) and its package.
  python -m installer --destdir="${pkgdir}" cli/dist/*.whl
  # Stack-management shell delegate invoked by `joidy up|down|status|logs|...`.
  install -Dm755 scripts/joidy.sh "${pkgdir}/usr/share/joidy/scripts/joidy.sh"
  # Vault bind-mount guard (#2260) — joidy.sh resolves it as
  # $SCRIPT_DIR/vault_path_guard.sh before `compose up`.
  install -Dm755 scripts/vault_path_guard.sh "${pkgdir}/usr/share/joidy/scripts/vault_path_guard.sh"
  # Startup wrapper run by the joidy.service ExecStart — the unit resolves
  # /etc/joidy/path (installed below) → /usr/share/joidy and execs
  # $dir/scripts/joidy_startup.sh.
  install -Dm755 scripts/joidy_startup.sh "${pkgdir}/usr/share/joidy/scripts/joidy_startup.sh"
  # Optional systemd --user units referenced by joidy.install's post_install
  # instructions (auto-start at login) and by `joidy idle` docs (persistent
  # idle watchdog). Not enabled by default — opt-in via
  # `systemctl --user enable --now joidy[ -idle-watchdog]`.
  install -Dm644 scripts/joidy.service "${pkgdir}/usr/lib/systemd/user/joidy.service"
  install -Dm644 scripts/joidy-idle-watchdog.service "${pkgdir}/usr/lib/systemd/user/joidy-idle-watchdog.service"
  install -Dm644 docker-compose.yml "${pkgdir}/usr/share/joidy/docker-compose.yml"
  # Compose overlays resolved relative to PROJECT_DIR (/usr/share/joidy):
  # power (POWER_MANAGEMENT_ENABLED=true → engine socket mount, #1278) and
  # release (pinned d4mag3/joidy-* image tags for release installs).
  install -Dm644 docker-compose.power.yml "${pkgdir}/usr/share/joidy/docker-compose.power.yml"
  install -Dm644 docker-compose.release.yml "${pkgdir}/usr/share/joidy/docker-compose.release.yml"
  install -Dm644 .env.example "${pkgdir}/usr/share/joidy/.env.example"
  # Backup sidecar scripts — docker-compose.yml bind-mounts ./scripts read-only
  # into the `backup` service.
  install -Dm755 scripts/db_backup.sh "${pkgdir}/usr/share/joidy/scripts/db_backup.sh"
  install -Dm755 scripts/db_backup_loop.sh "${pkgdir}/usr/share/joidy/scripts/db_backup_loop.sh"
  install -Dm644 /dev/stdin "${pkgdir}/etc/joidy/path" <<<"/usr/share/joidy"
}
