pkgname=simplelogin-server
pkgver=4.85.1
pkgrel=1
pkgdesc='Self-hosted SimpleLogin email alias server'
arch=('x86_64')
url='https://github.com/simple-login/app'
license=('AGPL-3.0-only')
install='simplelogin-server.install'

_slpgpver=0.2.0

depends=(
  'python'
  'gunicorn'
  'gnupg'
  'python-aiosmtpd'
  'python-aiospamc'
  'python-alembic'
  'python-arrow'
  'python-bcrypt'
  'python-blinker'
  'python-boto3'
  'python-cachetools'
  'python-cbor2'
  'python-click'
  'python-coloredlogs'
  'python-cryptography'
  'python-deprecated'
  'python-dkim'
  'python-dnspython'
  'python-dotenv'
  'python-email-validator'
  'python-flanker'
  'python-flask'
  'python-flask-admin'
  'python-flask-babel'
  'python-flask-cors'
  'python-flask-limiter'
  'python-flask-login'
  'python-flask-migrate'
  'python-flask-profiler'
  'python-flask-sqlalchemy'
  'python-flask-wtf'
  'python-gevent'
  'python-gnupg'
  'python-google-api-python-client'
  'python-google-auth-httplib2'
  'python-google-re2'
  'python-itsdangerous'
  'python-jwcrypto'
  'python-limits'
  'python-markupsafe'
  'python-memory-profiler'
  'python-pgpy'
  'python-phpserialize'
  'python-prometheus_client'
  'python-protobuf'
  'python-psycopg'
  'python-pycryptodome'
  'python-pyopenssl'
  'python-pyotp'
  'python-pyspf'
  'python-redis'
  'python-requests'
  'python-requests-oauthlib'
  'python-sentry_sdk'
  'python-sqlalchemy'
  'python-sqlalchemy-utils'
  'python-strictyaml'
  'python-tldextract'
  'python-twilio'
  'python-unidecode'
  'python-webauthn'
  'python-werkzeug'
  'python-wtforms'
)

makedepends=(
  'nodejs'
  'npm'
  'python-installer'
)

optdepends=(
  'postgresql: local PostgreSQL database server'
  'postfix: local MTA for inbound and outbound SimpleLogin mail'
  'postfix-pgsql: PostgreSQL-backed Postfix lookup maps'
  'nginx: reverse proxy for the web application'
  'valkey: Redis-compatible session and rate-limit backend'
  'spamassassin: optional spamd backend'
  'ipython: interactive SimpleLogin shell helper'
  'python-newrelic: New Relic metrics backend'
  'python-flask-debugtoolbar: optional Flask debug toolbar'
  'python-facebook-sdk: optional Facebook authentication support'
)

source=(
  "simplelogin-${pkgver}.tar.gz::https://github.com/simple-login/app/archive/refs/tags/v${pkgver}.tar.gz"
  "sl_pgp-${_slpgpver}-cp310-abi3-manylinux_2_34_x86_64.whl::https://github.com/simple-login/sl-pgp-rs/releases/download/${_slpgpver}/sl_pgp-${_slpgpver}-cp310-abi3-manylinux_2_34_x86_64.whl"
  'redis-unix-socket.patch'
  're2-compat.patch'
  'email-handler-listen-address.patch'
  'jwcrypto-api-compat.patch'
  'bcrypt5-compat.patch'
  'webauthn3-compat.patch'
  'sentry-sdk3-tracing.patch'
  'flask-babel4-admin.patch'
  'pyotp2-secret-length.patch'
  'monitoring-optional-newrelic.patch'
  'pg-trgm-migration.patch'
  'arch-compat-tests.patch'
  'simplelogin.service'
  'simplelogin-email.service'
  'simplelogin-job-runner.service'
  'simplelogin-cron@.service'
  'simplelogin-cron.target'
  'simplelogin.sysusers'
  'simplelogin.tmpfiles'
  'simplelogin.env.example'
)

sha256sums=('efa1340c187613ee85f57fbba03bc6fca98e0085efc7ecdafacbf301dc5b2825'
            '28ed8a1e5c93cac6489bcb41cf319e3a2a57f9e8958a674a5dc3ebc122bd0020'
            'a39c453c87ebda11593f0184f41957e75e8c474b130e96b733040703f743a23d'
            'cacad537c38d146f3cbc06a8e0b87f4f577e1f5cc880451f8be12df3be691d59'
            'bdb6a9596842ccac325b0366b248b994103f2cf2630ac76210d70a7d6057a358'
            'eeb93a89c79d70f963b42eefe9dec1172b58b0a6400822f9c25a10fbf21536ce'
            '829bd113b5ccf913c315e94fc52223b4c23da78efbd719c15c2f8162b7e3fe1e'
            'c2ae5bb5f4589b8c9d46080a9461188fec10af2c89eefdf3e6a97bc76c17fe45'
            'ae36b153d1f26fb33f9fd315584e4d675db415a1104ee4542a5e0b0ed029ea59'
            'b890d12c2974875304962dcc537988459cf1d0d828d6e848450b7731e22ee5ef'
            '2d6c5175d6bbd5800cb993c53cbaf61359ac27f3b8db6fd437d42642f18a6b15'
            '75d2e8d0f0d3292748311a9f49e67a08f0ea40570eb4602c6a7c9397955fac02'
            '25a7ecc14a35cfd8c11b30a360d5946f504cf15ce0d51ae7f3bde960c5c78d26'
            'aae1ee0fd9cdb46367f4ec618b04380ae5670072b4cb61b7d913311a8917fa11'
            '8e5f5fe52d6c72eda036bbc195ccc71140efb7829df7bae11e7667bf772b0061'
            'e6e594c7ca5d46fae0bfec33551741b1e3efe1515c444d7e33395d73bafae65e'
            '37a6a6569c1709c01cfc9026c275c5e468ccb812c12c2877174e365f06e2caa6'
            'd840b233f138c31cf578c254f6852fd92eab352c5695dd68af864a270125eb2d'
            '8231cf4f8a0b88359f7ae38b1e1d0b5a400a466590ad0ac4bd8787c1c53691e6'
            '5c42c5338fadb4a8be7fe6bf233332831074b27b331681ec95fed2f294d94792'
            '99732b7040b0aae127b0ac12b6b54f9603f59d8bb96130a437b2e93c3a1450a9'
            'ef36a13801de6c1d1f2d3649d8de0742556225fe06f44bdf13ec4186f4a4281f')

prepare() {
  cd "$srcdir/app-${pkgver}"

  patch --no-backup-if-mismatch -Np1 -i "$srcdir/redis-unix-socket.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/re2-compat.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/email-handler-listen-address.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/jwcrypto-api-compat.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/bcrypt5-compat.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/webauthn3-compat.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/sentry-sdk3-tracing.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/flask-babel4-admin.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/pyotp2-secret-length.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/monitoring-optional-newrelic.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/pg-trgm-migration.patch"
  patch --no-backup-if-mismatch -Np1 -i "$srcdir/arch-compat-tests.patch"
}

build() {
  cd "$srcdir/app-${pkgver}/static"

  npm install \
    --ignore-scripts \
    --no-audit \
    --no-fund \
    --package-lock=false
}

# Generate one systemd timer per job in upstream's crontab.yml
_install_cron_timers() {
  local unitdir="$pkgdir/usr/lib/systemd/system"
  local wants="$unitdir/simplelogin-cron.target.wants"
  local key value job minute hour rest

  install -d "$wants"

  while read -r key value; do
    case "$key" in
      command:)
        job="${value##*-j }"
        ;;
      schedule:)
        read -r minute hour rest <<< "$(cut -d'"' -f2 <<< "$value")"

        if [[ ! "$job" =~ ^[a-z_]+$ || "$rest" != '* * *' ]]; then
          echo "Unsupported crontab.yml entry: $job $value" >&2
          return 1
        fi

        cat > "$unitdir/simplelogin-cron@$job.timer" <<EOF
[Unit]
Description=SimpleLogin scheduled job timer: $job
PartOf=simplelogin-cron.target

[Timer]
OnCalendar=*-*-* ${hour/#\*\//0/}:${minute/#\*\//0/}:00
RandomizedDelaySec=2min
Persistent=true

[Install]
WantedBy=timers.target
EOF
        ln -s "../simplelogin-cron@$job.timer" "$wants/"
        job=
        ;;
    esac
  done < crontab.yml
}

package() {
  cd "$srcdir/app-${pkgver}"

  install -d "$pkgdir/usr/lib/simplelogin"
  cp -a . "$pkgdir/usr/lib/simplelogin/"

  rm -rf \
    "$pkgdir/usr/lib/simplelogin/.github" \
    "$pkgdir/usr/lib/simplelogin/tests" \
    "$pkgdir/usr/lib/simplelogin/docs"

  rm -f \
    "$pkgdir/usr/lib/simplelogin/Dockerfile" \
    "$pkgdir/usr/lib/simplelogin/.dockerignore" \
    "$pkgdir/usr/lib/simplelogin/requirements.lock" \
    "$pkgdir/usr/lib/simplelogin/requirements-dev.lock" \
    "$pkgdir/usr/lib/simplelogin/poetry.lock" \
    "$pkgdir/usr/lib/simplelogin/uv.lock"

  rm -rf "$pkgdir/usr/lib/simplelogin/static/upload"
  ln -s /var/lib/simplelogin/upload \
    "$pkgdir/usr/lib/simplelogin/static/upload"

  python -m installer \
    --destdir="$pkgdir" \
    "$srcdir/sl_pgp-${_slpgpver}-cp310-abi3-manylinux_2_34_x86_64.whl"

  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -Dm644 README.md \
    "$pkgdir/usr/share/doc/$pkgname/README.md"

  install -Dm644 example.env \
    "$pkgdir/usr/share/doc/$pkgname/example.env"

  install -Dm640 "$srcdir/simplelogin.env.example" \
    "$pkgdir/etc/simplelogin/simplelogin.env.example"

  install -Dm644 "$srcdir/simplelogin.service" \
    "$pkgdir/usr/lib/systemd/system/simplelogin.service"

  install -Dm644 "$srcdir/simplelogin-email.service" \
    "$pkgdir/usr/lib/systemd/system/simplelogin-email.service"

  install -Dm644 "$srcdir/simplelogin-job-runner.service" \
    "$pkgdir/usr/lib/systemd/system/simplelogin-job-runner.service"

  install -Dm644 "$srcdir/simplelogin-cron@.service" \
    "$pkgdir/usr/lib/systemd/system/simplelogin-cron@.service"

  install -Dm644 "$srcdir/simplelogin-cron.target" \
    "$pkgdir/usr/lib/systemd/system/simplelogin-cron.target"

  _install_cron_timers

  install -Dm644 "$srcdir/simplelogin.sysusers" \
    "$pkgdir/usr/lib/sysusers.d/simplelogin.conf"

  install -Dm644 "$srcdir/simplelogin.tmpfiles" \
    "$pkgdir/usr/lib/tmpfiles.d/simplelogin.conf"
}
