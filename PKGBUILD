# Maintainer: Nikolas Koesling <nikolas@koesling.info>

pkgname=buildnumber-generator
pkgver=2.0.0
pkgrel=2
pkgdesc="Generate version specific build numbers from build IDs (e.g. GitLab CI_PIPELINE_IID)"
url="https://gitlab.com/NikolasK-source/buildnumber-generator"
license=('GPL-3.0-or-later')
arch=('any')
depends=('python>=3.11' 'python-colorlog' 'python-json-cmd-server>=2.0')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
optdepends=('python-psycopg2: PostgreSQL backend'
            'python-mysql-connector: MySQL backend'
            'python-pymssql: MSSQL backend')
backup=('etc/buildnumber-generator.toml')
source=("git+${url}.git#tag=v${pkgver}"
        "git+https://gitlab.com/NikolasK-source-pythonlib/exec_cmd.git"
        "$pkgname.service"
        "$pkgname-sysusers.conf"
        "$pkgname-tmpfiles.conf")
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

prepare() {
    cd "$pkgname"
    # exec_cmd is only needed by the tests
    git submodule init exec_cmd
    git config submodule.test/exec_cmd.url "$srcdir/exec_cmd"
    git -c protocol.file.allow=always submodule update exec_cmd
}

build() {
    cd "$pkgname"
    python -m build --wheel --no-isolation
}

check() {
    cd "$pkgname"
    python -m pytest test
}

package() {
    cd "$pkgname"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm640 cfg_systemd.toml "$pkgdir/etc/buildnumber-generator.toml"
    install -Dm644 "$srcdir/$pkgname.service" "$pkgdir/usr/lib/systemd/system/$pkgname.service"
    install -Dm644 "$srcdir/$pkgname-sysusers.conf" "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"
    install -Dm644 "$srcdir/$pkgname-tmpfiles.conf" "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"
}
