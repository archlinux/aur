# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=hybridsocial
pkgver=2026.11.0
pkgrel=2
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
sha256sums=('ad15fa344103361dfb778a66c5d5991b114377f36c7247d69364dbee63aa7eaf'
            '7d3923ed9fd16d83a3736a53fbf96babb83f11fc471cca925e2acb9b52e20051'
            'ce0478ccb8fbef7699fe88dc68cf3f81d1733a25d015c70c6b27e4d7f561dec4'
            '2a4d8671607b7a29db71b619077ef0186fba483216f1906eff56d41cd0bdc22b'
            '071317aa6d46b86714cb4a8713be9bb1129e8e0b6cd27271c586a04963bb2dff'
            'fd8d927095109020edf48989611ae9d053f969aaf70f2eb4ba6483642e43af32'
            '0cf8b5f6e154a8024390dd1ca0c60e4eadd9bfa7ee2726a1e78eafbfcdd0cad4'
            'a5f5a1db0f46195b7ce3b5dbde2926480413fd8bd13cee07f08afd07681b4e23'
            'b6a78eb74c64a460f8e8ee08ed00fb9245c513a77ceb016c70e4ef1fb631d87e')

prepare() {
  cd "$pkgname-$pkgver"
  # Bind the API to loopback only: it is reached through the reverse proxy, as in upstream's compose file
  sed -i 's/ip: {0, 0, 0, 0, 0, 0, 0, 0}/ip: {127, 0, 0, 1}/' backend/config/runtime.exs
  cp frontend/svelte.config.node.js frontend/svelte.config.js
  # The fixture's fixed publish date is now past the 24h edit window of remote posts: upstream's later fix (published now)
  sed -i 's|"published" => "2026-11-13T10:00:00Z",|"published" => DateTime.utc_now() \|> DateTime.to_iso8601(),|' backend/test/hybridsocial/federation/remote_media_only_test.exs
  # A raw unique_integer can push test handles past 20 characters: upstream's later fix (a base-36 suffix of at most 4 characters)
  sed -i 's|uniq = :erlang.unique_integer(\[:positive\])$|uniq = :erlang.unique_integer([:positive]) \|> rem(36 ** 4) \|> Integer.to_string(36) \|> String.downcase()|' backend/test/hybridsocial_web/controllers/crawler_controller_test.exs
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
  cd "$pkgname-$pkgver/backend"
  export MIX_HOME="$srcdir"/mix HEX_HOME="$srcdir"/hex MIX_ENV=test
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
  # The build's cookie would be the same on every server: it is set in hybridsocial.env instead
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
