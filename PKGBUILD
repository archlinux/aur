# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Git variant of python-modelscope (the ModelScope umbrella framework),
# tracking the upstream main branch. Takes over the chroot role of the
# former local python-modelscope shadow: funasr-rocm-gfx90a-git and
# mineru-rocm-gfx90a-git hard-require the umbrella at runtime (upstream
# Requires-Dist: modelscope / modelscope>=1.39.1), and the third-party AUR
# python-modelscope (Astro_angelfish, out-of-date) cannot be injected into
# devtools chroots. Upstream cuts release tags on separate branches
# (v1.40.3 is not reachable from main), so pkgver() reads
# modelscope/version.py instead of `git describe`. _commit is pinned for
# reproducibility and moved forward by lilac (update_on: GitHub commits
# API); its diff line satisfies the -git AUR gate (pkgver/pkgrel-only
# diffs never pass it).

_commit='d5e038e15ac9166ba23091c07265b165b8b5543e'
pkgname=python-modelscope-git
_pkgname=modelscope
pkgver=1.40.3.r2961.gd5e038e
pkgrel=2
pkgdesc='ModelScope: bring the notion of Model-as-a-Service to life (git version)'
arch=('any')
url='https://github.com/modelscope/modelscope'
license=('Apache-2.0')
# Versioned provide, rewritten by lilac pre_build from upstream version.py
# at the pinned commit (same mechanism as python-modelscope-hub-git).
provides=('python-modelscope=1.40.3')
conflicts=('python-modelscope')
depends=(
  'python'
  'python-filelock'
  'python-modelscope-hub>=0.7.0'
  'python-packaging'
  'python-requests>=2.25'
  'python-setuptools'
  'python-tqdm>=4.64.0'
  'python-urllib3>=1.26'
)
makedepends=('git' 'python-build' 'python-installer' 'python-wheel') # setuptools is a runtime dep here
source=("$_pkgname::git+https://github.com/modelscope/modelscope.git#commit=$_commit")
b2sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  local _ver
  _ver=$(sed -n "s/^__version__ *= *['\"]\([^'\"]*\)['\"].*$/\1/p" modelscope/version.py)
  printf '%s.r%s.g%s' "${_ver:-0}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$_pkgname"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
