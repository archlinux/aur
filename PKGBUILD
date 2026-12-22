# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=hybridsocial
pkgver=2026.12.2
pkgrel=1
pkgdesc="Self-hosted social network federated over ActivityPub (server)"
arch=('x86_64')
url="https://github.com/qfiber/hybridsocial"
license=('AGPL-3.0-only')
depends=('ffmpeg'
         'glibc'
         'libgcc'
         'libstdc++'
         'ncurses'
         'nodejs'
         'openssl'
         'perl-image-exiftool'
         'zlib')
makedepends=('elixir'
             'erlang'
             'git'
             'npm')
checkdepends=('postgresql'
              'valkey')
optdepends=('postgresql: local database'

            'valkey: local cache'

            'nats-server: events between servers'

            'postgresql-libs: database backups from the admin panel'

            'libvips: image optimization of uploads'

            'caddy: reverse proxy'

            'clamav: scan uploads'

            'opensearch: search backend'
            'meilisearch: search backend')
backup=('etc/hybridsocial/hybridsocial.env')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "$pkgname.env"
        "$pkgname.install"
        "$pkgname.sysusers"
        "$pkgname.tmpfiles"
        "$pkgname-backend.service"
        "$pkgname-frontend.service"
        "$pkgname.sh"
        "Caddyfile.example")
sha256sums=('d410decd732ce33595c2936640057374691363f496407f9d0dfaab8112be7cb4'
            '7d3923ed9fd16d83a3736a53fbf96babb83f11fc471cca925e2acb9b52e20051'
            'abc4b7d6a2b4c34df4a3b751f8e1b7da8cce4ecea106213c64fb8c0fa3fb7453'
            '2a4d8671607b7a29db71b619077ef0186fba483216f1906eff56d41cd0bdc22b'
            '64afb874857d78d111948f9b0c4ab0a6e10b2ee3a4fcdf2e6d8cc8f64c0d4ed2'
            'a06dca5c058d93cbb73854162dae40414e6dac2ca95420cf993bdfec75da395e'
            '0cf8b5f6e154a8024390dd1ca0c60e4eadd9bfa7ee2726a1e78eafbfcdd0cad4'
            '534ad1283ac18e5167b86711ab39f61e9f140e0f0adc4513213d006328bb2ecd'
            '170347e740d40f7f6cfa204a02a489ce630e55b6a657fb76e44b9629edda972a')

prepare() {
  cd "$pkgname-$pkgver"
  # Bind the API to loopback only: it is reached through the reverse proxy, as in upstream's compose file
  sed -i 's/ip: {0, 0, 0, 0, 0, 0, 0, 0}/ip: {127, 0, 0, 1}/' backend/config/runtime.exs
  cp frontend/svelte.config.node.js frontend/svelte.config.js
}

build() {
  cd "$pkgname-$pkgver/backend"
  export MIX_HOME="$srcdir"/mix HEX_HOME="$srcdir"/hex MIX_ENV=prod npm_config_cache="$srcdir"/npm-cache
  mix local.hex --force
  mix local.rebar --force
  mix deps.get --only prod
  mix release
  cd ../frontend
  npm ci
  NODE_ENV=production VITE_WEB_SHA=$pkgver npm run build
  npm prune --omit=dev
}

check() {
  cd "$pkgname-$pkgver/frontend"
  node --test scripts/user-stream.test.mjs scripts/theme-vars.test.mjs
  cd ../backend
  export MIX_HOME="$srcdir"/mix HEX_HOME="$srcdir"/hex MIX_ENV=test PATH="$PATH:/usr/bin/vendor_perl"
  mix deps.get
  initdb -D "$srcdir"/pgdata -U hybridsocial --auth=trust
  pg_ctl -D "$srcdir"/pgdata -o "-k $srcdir -c listen_addresses=localhost" -w start
  valkey-server --bind 127.0.0.1 --port 6379 --dir "$srcdir" --daemonize yes --pidfile "$srcdir"/valkey.pid
  mix test || { pg_ctl -D "$srcdir"/pgdata -m fast stop; kill "$(cat "$srcdir"/valkey.pid)"; return 1; }
  pg_ctl -D "$srcdir"/pgdata -m fast stop
  kill "$(cat "$srcdir"/valkey.pid)"
}

package() {
  cd "$pkgname-$pkgver"
  install -d "$pkgdir"/usr/lib/$pkgname/frontend
  cp -a backend/_build/prod/rel/$pkgname "$pkgdir"/usr/lib/$pkgname/backend
  rm "$pkgdir"/usr/lib/$pkgname/backend/releases/COOKIE
  cp -a frontend/build frontend/node_modules frontend/package.json "$pkgdir"/usr/lib/$pkgname/frontend/
  install -Dm755 docker/generate-secrets.sh -t "$pkgdir"/usr/share/$pkgname/
  install -Dm644 caddy-conf/Caddyfile -t "$pkgdir"/usr/share/doc/$pkgname/
  install -Dm644 ../Caddyfile.example -t "$pkgdir"/usr/share/doc/$pkgname/
  install -Dm644 README.md -t "$pkgdir"/usr/share/doc/$pkgname/
  install -Dm755 ../$pkgname.sh "$pkgdir"/usr/bin/$pkgname
  install -Dm640 ../$pkgname.env "$pkgdir"/etc/$pkgname/$pkgname.env
  install -Dm644 ../$pkgname.sysusers "$pkgdir"/usr/lib/sysusers.d/$pkgname.conf
  install -Dm644 ../$pkgname.tmpfiles "$pkgdir"/usr/lib/tmpfiles.d/$pkgname.conf
  install -Dm644 ../$pkgname-backend.service ../$pkgname-frontend.service -t "$pkgdir"/usr/lib/systemd/system/
}
