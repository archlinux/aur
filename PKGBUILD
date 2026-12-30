# Maintainer: Muhammad Hamza <github.com/Hamza-b93>
# "anvil" was already taken on the AUR by an unrelated project, hence the
# pkgname suffix below; the upstream project and repo are still just Anvil.
pkgname=anvil-manager
pkgver=0.8.2
pkgrel=1
pkgdesc="A self-hosted pacman GUI"
arch=('any')
url="https://github.com/Hamza-b93/anvil"
license=('MIT')
depends=('python' 'python-fastapi' 'uvicorn' 'python-websockets' 'pacman-contrib' 'polkit')
optdepends=('yay: AUR search/install/remove support'
            'rate-mirrors: refreshing the Arch and Chaotic-AUR mirror lists'
            'flatpak: Flatpak application support'
            'snapd: Snap package support'
            'nix: Nix package manager support'
            'homebrew: Homebrew package manager support')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
provides=('anvil')
conflicts=('anvil')
# GitHub's archive tarball keeps the repo's own casing (Anvil-$pkgver), not
# $pkgname-$pkgver — the two diverge now that pkgname != the repo name.
_srcdir="Anvil-$pkgver"
source=("$pkgname-$pkgver.tar.gz::https://github.com/Hamza-b93/anvil/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('657e57f276e80c1eb9f3d5fd2f90a690ae84e774b24b70360c5664c8969cee9b')

build() {
  cd "$_srcdir"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_srcdir"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
