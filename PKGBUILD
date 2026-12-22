# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgbase=lava
pkgname=('lava-common' 'lava-docker-worker' 'lava-server')
pkgver=2026.12
pkgrel=3
pkgdesc="Linaro Automated Validation Architecture"
arch=('any')
url="https://gitlab.com/lava/lava"
license=('GPL-2.0-or-later')
makedepends=('python')
checkdepends=('python-yaml' 'python-voluptuous' 'python-jinja' 'python-requests' 'python-sentry_sdk'
              'python-pyudev' 'python-urllib3')
source=("https://gitlab.com/lava/lava/-/archive/$pkgver/lava-$pkgver.tar.gz"
        'lava-server.sysusers'
        'lava-server.tmpfiles')
sha256sums=('e5756debe86dc878a5bbbb98c9dc8f48a254b33154a9f272a25be7239376006d'
            'fff67f5b39481fd6ddb996cb184ae4fbfa814bac46c9556a9a51b9914a698d6a'
            '841e8287ba18aaa43d16a98d06efeb2591cac5b7a47574e218e4c34ff187a4dd')

_site() {
  python -c 'import site; print(site.getsitepackages()[0])'
}

_install_module() {
  local site
  site="$(_site)"
  install -d "$pkgdir$site"
  cp -r "$1" "$pkgdir$site/"
  find "$pkgdir$site/$1" -name '__pycache__' -prune -exec rm -rf {} +
  python -m compileall -q -o 0 -o 1 -s "$pkgdir" -p / "$pkgdir$site/$1"
}

check() {
  cd "lava-$pkgver"
  PYTHONPATH="$PWD" python -c 'import lava_common.worker, lava_common.schemas, lava_dispatcher_host.docker_worker, lava_dispatcher_host.server'
  PYTHONPATH="$PWD" python lava_dispatcher_host/lava-docker-worker --help >/dev/null
  python -m compileall -q lava_server lava_scheduler_app lava_results_app lava_rest_app linaro_django_xmlrpc
}

package_lava-common() {
  pkgdesc="LAVA common modules shared by the server and workers"
  depends=('python' 'python-yaml' 'python-voluptuous' 'python-jinja' 'python-requests' 'python-sentry_sdk')

  cd "lava-$pkgver"
  _install_module lava_common
  install -Dm755 share/lava-schema.py "$pkgdir/usr/share/lava-common/lava-schema.py"
}

package_lava-docker-worker() {
  pkgdesc="LAVA worker that runs the dispatcher in Docker containers (lava-dispatcher-host)"
  depends=("lava-common=$pkgver-$pkgrel" 'python' 'python-jinja' 'python-requests' 'python-urllib3'
           'python-pyudev' 'python-sentry_sdk' 'docker' 'bpf')
  optdepends=('python-bcc: share USB devices with job containers'
              'linux-headers: kernel headers for bcc when the kheaders module is not available')
  provides=('lava-dispatcher-host')
  backup=('etc/lava-dispatcher-host/lava-docker-worker')

  cd "lava-$pkgver"
  _install_module lava_dispatcher_host
  local bin
  for bin in lava-docker-worker lava-dispatcher-host lava-dispatcher-host-server; do
    install -Dm755 "lava_dispatcher_host/$bin" "$pkgdir/usr/bin/$bin"
  done
  install -Dm644 -t "$pkgdir/usr/lib/systemd/system" \
    etc/lava-docker-worker.service etc/lava-docker-worker@.service \
    etc/lava-dispatcher-host.service etc/lava-dispatcher-host.socket
  install -Dm600 etc/lava-docker-worker "$pkgdir/etc/lava-dispatcher-host/lava-docker-worker"
  install -Dm644 etc/lava-dispatcher-host-modules.conf "$pkgdir/usr/lib/modules-load.d/lava-dispatcher-host.conf"
  install -Dm644 -t "$pkgdir/etc/logrotate.d" \
    etc/logrotate.d/lava-dispatcher-host-log etc/logrotate.d/lava-docker-worker-log
  PYTHONPATH="$PWD" python -c 'import sys; sys.argv[0] = "/usr/bin/lava-dispatcher-host"
from lava_dispatcher_host.udev import get_udev_rules
print(get_udev_rules(), end="")' >99-lava-dispatcher-host.rules
  install -Dm644 99-lava-dispatcher-host.rules "$pkgdir/usr/lib/udev/rules.d/99-lava-dispatcher-host.rules"
  install -dm755 "$pkgdir/var/log/lava-dispatcher-host" "$pkgdir/var/lib/lava/dispatcher/tmp"
}

package_lava-server() {
  pkgdesc="LAVA server: web interface, scheduler and job API"
  depends=("lava-common=$pkgver-$pkgrel" 'python' 'python-django>=5.2' 'python-django-rest-framework'
           'python-drf-extensions' 'python-django-filter'
           'python-django-tables2' 'python-django-allauth' 'python-django-environ' 'python-celery'
           'python-dateutil' 'python-tzlocal'
           'python-asgiref' 'python-aiohttp' 'python-defusedxml' 'python-jinja' 'python-junit-xml'
           'python-more-itertools' 'python-psycopg2' 'python-pyzmq' 'python-requests' 'python-tappy'
           'python-whitenoise' 'python-yaml' 'python-voluptuous' 'python-sentry_sdk' 'gunicorn')
  optdepends=('postgresql: local database server'
              'apache: reverse proxy, see /usr/share/lava-server/apache2/lava-server.conf'
              'nginx: reverse proxy'
              'python-django-auth-ldap: LDAP login'
              'python-mozilla-django-oidc: OpenID Connect login'
              'python-pymongo: store job logs in MongoDB'
              'python-gevent: gevent gunicorn workers')
  backup=('etc/lava-server/env.yaml'
          'etc/lava-server/lava-celery-worker'
          'etc/lava-server/lava-publisher'
          'etc/lava-server/lava-scheduler'
          'etc/lava-server/lava-server-gunicorn')
  install=lava-server.install

  cd "lava-$pkgver"
  local mod site
  site="$(_site)"
  for mod in lava_server lava_scheduler_app lava_results_app lava_rest_app linaro_django_xmlrpc; do
    _install_module "$mod"
  done
  install -Dm755 manage.py "$pkgdir/usr/bin/lava-server"

  install -Dm644 -t "$pkgdir/etc/lava-server" \
    etc/env.yaml etc/lava-celery-worker etc/lava-publisher etc/lava-scheduler etc/lava-server-gunicorn
  install -dm755 "$pkgdir/etc/lava-server/settings.d"
  install -Dm644 -t "$pkgdir/usr/lib/systemd/system" \
    etc/lava-celery-worker.service etc/lava-publisher.service \
    etc/lava-scheduler.service etc/lava-server-gunicorn.service
  sed -i 's#/usr/bin/gunicorn3 #/usr/bin/gunicorn #' "$pkgdir/usr/lib/systemd/system/lava-server-gunicorn.service"
  install -Dm644 -t "$pkgdir/etc/logrotate.d" \
    etc/logrotate.d/django-log etc/logrotate.d/lava-celery-worker-log etc/logrotate.d/lava-publisher-log \
    etc/logrotate.d/lava-scheduler-log etc/logrotate.d/lava-server-gunicorn-log

  install -Dm644 etc/dispatcher.yaml "$pkgdir/usr/share/lava-server/dispatcher.yaml"
  install -Dm644 etc/lava-server.conf "$pkgdir/usr/share/lava-server/apache2/lava-server.conf"
  install -Dm644 -t "$pkgdir/usr/share/lava-server/device-types" etc/dispatcher-config/device-types/*.jinja2

  local static="$pkgdir/usr/share/lava-server/static"
  install -dm755 "$static"
  ln -s "$site/django/contrib/admin/static/admin" "$static/admin"
  ln -s "$site/rest_framework/static/rest_framework" "$static/rest_framework"
  ln -s "$site/lava_scheduler_app/static/lava_scheduler_app" "$static/lava_scheduler_app"
  ln -s "$site/lava_results_app/static/lava_results_app" "$static/lava_results_app"
  ln -s "$site/lava_server/static/lava_server" "$static/lava_server"
  ln -s "$site/lava_server/static/lava_server" "$static/lava-server"

  install -Dm644 "$srcdir/lava-server.sysusers" "$pkgdir/usr/lib/sysusers.d/lava-server.conf"
  install -Dm644 "$srcdir/lava-server.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/lava-server.conf"
}
