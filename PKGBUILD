# Maintainer: Joidy App <https://github.com/Axel-DaMage/joidy>
pkgname=joidy
pkgver=2.5.1
_tag=${pkgver//_/-}
pkgrel=1
pkgdesc="Personal knowledge management with gamification"
arch=('any')
url="https://joidy-web.vercel.app"
license=('AGPL3')
depends=('docker' 'python' 'python-typer' 'python-httpx' 'python-jmespath')
makedepends=('python-build' 'python-installer' 'python-hatchling')
install=joidy.install
source=("https://github.com/Axel-DaMage/joidy/archive/v${_tag}.tar.gz"
        "joidy.install")
sha256sums=('dd005842d674023272ed964146d45e9d1995f6fce4b6477db07f2bedcf2447b5' '06bb52685ba83d76def31afc9b906720833ec4119a87fe18ff7edd0e9b419f66')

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
  install -Dm644 docker-compose.yml "${pkgdir}/usr/share/joidy/docker-compose.yml"
  install -Dm644 .env.example "${pkgdir}/usr/share/joidy/.env.example"
  # Backup sidecar scripts — docker-compose.yml bind-mounts ./scripts read-only
  # into the `backup` service.
  install -Dm755 scripts/db_backup.sh "${pkgdir}/usr/share/joidy/scripts/db_backup.sh"
  install -Dm755 scripts/db_backup_loop.sh "${pkgdir}/usr/share/joidy/scripts/db_backup_loop.sh"
  install -Dm644 /dev/stdin "${pkgdir}/etc/joidy/path" <<<"/usr/share/joidy"
}
