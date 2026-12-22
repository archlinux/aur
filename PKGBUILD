# Maintainer: Agil Mammadov <mammadovagil@proton.me>
# Maintainer: Kevin Deldycke <kevin at deldycke dot com>>
# Contributor: Michał Wojdyła < micwoj9292 at gmail dot com >
# Contributor: Sidney Kuyateh <autinerd-arch@kuyateh.eu>

pkgname=meta-package-manager
_pkgname=${pkgname//-/_}
pkgver=8.4.0
pkgrel=1
pkgdesc='A wrapper around all package managers'
url='https://mpm.run/'
makedepends=(python-build python-installer python-uv-build)
depends=(python 'python-click-extra>=10.4' 'python-extra-platforms>=15' python-tomli-w 'python-tomlrt>=2.2')
checkdepends=(python-pytest python-pytest-cov python-pytest-randomly python-pytest-xdist python-yaml)
optdepends=('apt: support for apt packages'
            'rust: support for Rust packages'
            'composer: support for PHP composer packages'
            'dnf: support for RPM packages'
            'portage: support for Gentoo packages'
            'flatpak: support for Flatpak packages'
            'rubygems: support for Ruby packages'
            'npm: support for Node.js packages'
            'opkg: support for OPKG packages'
            'pacaur: support for AUR packages'
            'pacman: support for Pacman packages'
            'paru: support for AUR packages'
            'python-pip: support for Python packages'
            'python-pipx: support for Python pipx packages'
            'python-cyclonedx-lib: SBOM CycloneDX output (mpm sbom)'
            'python-spdx-tools: SBOM SPDX output (mpm sbom)'
            'python-packageurl: SBOM output (mpm sbom)'
            'snapd: support for Snap packages'
            'steamcmd: support for Steam games'
            'uv: support for Python packages'
            'code: support for VSCode extensions'
            'yarn: support for Node packages'
            'yay: support for AUR packages'
            'zypper: support for RPM packages')
license=('GPL-2.0-or-later')
arch=('any')
source=("$pkgname-$pkgver.tar.gz::https://files.pythonhosted.org/packages/source/${pkgname::1}/$pkgname/$_pkgname-$pkgver.tar.gz")
sha512sums=('fba601b8d9d1f6d873822fd2aa1d0fe2cf7246d7e65e265a94913d9cbd4a2670090e5d1289e8a1047c8fb3a986757397df0df43c6d7ac441beb5494fc9992355')

build() {
    cd "$srcdir/$_pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$srcdir/$_pkgname-$pkgver"
    python -m venv --system-site-packages test-env
    test-env/bin/python -m installer dist/*.whl
    test-env/bin/python -m pytest -m "not integration"
}

package() {
    cd "$srcdir/$_pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" license
}
