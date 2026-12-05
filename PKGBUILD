# Maintainer: Firstpick <firstpick1992 at proton dot me>

pkgname=sync-agent-skills
pkgver=0.5.3.r93.g27e710f
pkgrel=1
pkgdesc='Desktop GUI for sharing unchanged Agent Skills and supported native settings'
arch=('any')
url='https://github.com/Firstp1ck/sync-agent-skills'
license=('MIT')
depends=(
    'python>=3.11'
    'python-yaml>=6'
    'python-yaml<7'
    'pyside6>=6.8'
    'pyside6<7'
    'qt6-declarative'
    'qt6-svg'
    'qt6-wayland'
    'hicolor-icon-theme'
)
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('desktop-file-utils' 'nodejs')
optdepends=('nodejs: Pi/OMP saved-profile integration with separately installed supported extensions')
provides=("skill-manager=$pkgver" "omarchy-skill-manager=$pkgver")
conflicts=('skill-manager' 'omarchy-skill-manager')
# The portable desktop candidate is newer than the Omarchy-only v0.5.3 tag.
# Keep this fixed source until upstream publishes a new portable release.
source=("$pkgname::git+$url.git#commit=27e710f6018457bbe2f1d02675292fa0e2aa01f1")
sha256sums=('066dcd2bfe0d9f399c860905c6fc3c7e8dad134199cccab6ab4cae9568332dad')

build() {
    cd "$pkgname" || return
    python -m build --wheel --no-isolation
}

check() (
    cd "$pkgname" || exit
    # The runtime helper rejects shared writable ancestors such as /tmp.
    test_tmp=$(mktemp -d "$PWD/.check-tmp.XXXXXX")
    trap 'rm -rf -- "$test_tmp"' EXIT
    export TMPDIR="$test_tmp"
    export QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software QML_DISABLE_DISK_CACHE=1
    desktop-file-validate packaging/sync-agent-skills.desktop
    python -m unittest discover -s tests -v
    python scripts/release.py
)

package() {
    cd "$pkgname" || return
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
