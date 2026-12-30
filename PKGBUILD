gitname=yewtube-search-python
oldname=${gitname//yew/you}
pkgname=$gitname-git

pkgver() {
  cd $gitname
  printf '%s.r%s.g%s' "$(awk -F'"' '/^ *version=/{print $2}' setup.py)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}
pkgver=1.6.7.r278.g0b64942
pkgrel=1
pkgdesc="yewtube's fork of youtube-search-python"
arch=("any")
url="https://github.com/iamtalhaasghar/$gitname"
license=('MIT')
depends=(python-httpx)
makedepends=(git python-build python-installer python-setuptools python-wheel)
optdepends=()
provides=( {python-,}{$oldname,ytsp}{,-git} {python-,}$gitname{,-git}=$pkgver)
conflicts=({python-,}{$oldname,ytsp}{,-git} {python-,}$gitname{,-git})
source=("git+$url.git")
md5sums=("SKIP")

prepare() {
  cd $gitname/${oldname//-}
  touch handlers/__init__.py

  # until upstream accepts fix
  sed -Ei 's/(, )?proxies=self\.proxy//g' core/requests.py
}

build() {
  cd $gitname
  python -m build --wheel --no-isolation
}

package() {
  cd $gitname
  python -m installer --destdir="$pkgdir" dist/*.whl
}
