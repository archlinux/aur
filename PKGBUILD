# Maintainer: Terry Geng <terry@terriex.com>
# AUR package for nginx-simple-login.

pkgname=nginx-simple-login
pkgver=0.3
pkgrel=1
pkgdesc="Lightweight authentication service backend for nginx auth_request"
arch=('any')
url="https://github.com/TerryGeng/nginx-simple-login"
license=('LGPL-2.0-or-later')
depends=('python' 'python-flask' 'python-pyyaml' 'python-waitress')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0fcf52ec68e70df3a8cfe9ab54317c02191aff48d5e44478ab0254f913809d6d')

build() {
  cd nginx-simple-login-$pkgver
  python -m build --wheel --no-isolation
}

package() {
  cd nginx-simple-login-$pkgver

  # Python package (installs nslogind / nslogin-user into usr/bin)
  python -m installer --destdir="$pkgdir" dist/*.whl

  # systemd unit and dedicated user (files sit next to this PKGBUILD
  # in the AUR repo root)
  install -Dm644 "$startdir/nslogin.service" \
    "$pkgdir/usr/lib/systemd/system/nslogin.service"
  install -Dm644 "$startdir/nginx-simple-login.sysusers.conf" \
    "$pkgdir/usr/lib/sysusers.d/nginx-simple-login.conf"

  # Example configuration (admin copies and adapts it; upgrades never
  # clobber a live /etc config)
  install -Dm644 config.example.yaml \
    "$pkgdir/usr/share/nginx-simple-login/config.example.yaml"
}

# Create/remove the nslogin system user with the package.
post_install() {
  systemd-sysusers nginx-simple-login.conf
}

post_remove() {
  if getent passwd nslogin >/dev/null; then
    if [[ -z "$(getent group nslogin)" ]]; then
      groupdel nslogin
    fi
    userdel nslogin
  fi
}
