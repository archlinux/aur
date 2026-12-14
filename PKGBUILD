# Maintainer: Damian Höster <damian.hoester@posteo.de>

pkgname=prettier-plugin-svelte
pkgver=4.2.0
pkgrel=1
pkgdesc='Svelte plugin for Prettier'
arch=(any)
url=https://github.com/sveltejs/prettier-plugin-svelte
license=(
  MIT
  Apache-2.0
)
depends=(
  'nodejs>=20'
  'prettier>=3.0.0'
  'prettier<4.0.0'
)
makedepends=(pnpm)
source=($pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgname@$pkgver.tar.gz)
sha256sums=(8b4e64c6c97bcbed42a42af02298e9ab4b44620cac79baaf14a90286a5b46fbb)

prepare() {
  cd $pkgname-$pkgname-$pkgver

  export XDG_CACHE_HOME="$srcdir"/cache
  export XDG_STATE_HOME="$srcdir"/state
  export npm_config_manage_package_manager_versions=false

  pnpm install --frozen-lockfile --ignore-scripts --store-dir "$srcdir"/pnpm-store
}

build() {
  cd $pkgname-$pkgname-$pkgver

  export XDG_CACHE_HOME="$srcdir"/cache
  export XDG_STATE_HOME="$srcdir"/state
  export npm_config_manage_package_manager_versions=false

  pnpm build
}

check() {
  cd $pkgname-$pkgname-$pkgver

  export XDG_CACHE_HOME="$srcdir"/cache
  export XDG_STATE_HOME="$srcdir"/state
  export npm_config_manage_package_manager_versions=false

  pnpm test
}

package() {
  cd $pkgname-$pkgname-$pkgver

  local _moddir=/usr/lib/node_modules/$pkgname
  install -dm755 "$pkgdir$_moddir"/node_modules

  install -Dm644 \
    package.json \
    plugin.js \
    plugin.js.map \
    browser.js \
    index.d.ts \
    -t "$pkgdir$_moddir"

  # Bundle the locked svelte peer dependency since Arch has no svelte package;
  # prettier is resolved from /usr/lib/node_modules/prettier.
  node -e '
    const fs = require("fs");
    const path = require("path");
    const dest = process.argv[1];
    const seen = new Map();

    function copyPkg(dir) {
      const real = fs.realpathSync(dir);
      const pkg = JSON.parse(fs.readFileSync(path.join(real, "package.json"), "utf8"));
      const existing = seen.get(pkg.name);
      if (existing) {
        if (existing !== pkg.version) {
          throw new Error(`Conflicting versions for ${pkg.name}: ${existing} vs ${pkg.version}`);
        }
        return;
      }
      seen.set(pkg.name, pkg.version);

      const target = path.join(dest, pkg.name);
      fs.mkdirSync(path.dirname(target), { recursive: true });
      fs.cpSync(real, target, {
        recursive: true,
        filter: (src) => path.basename(src) !== "node_modules",
      });

      const parent = path.dirname(real);
      const nm = pkg.name.startsWith("@") ? path.dirname(parent) : parent;
      for (const dep of Object.keys(pkg.dependencies || {})) {
        copyPkg(path.join(nm, dep));
      }
    }

    copyPkg("node_modules/svelte");
  ' "$pkgdir$_moddir"/node_modules

  find "$pkgdir$_moddir"/node_modules -type d -exec chmod 755 {} +
  find "$pkgdir$_moddir"/node_modules -type f -exec chmod 644 {} +

  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname
  install -Dm644 README.md -t "$pkgdir"/usr/share/doc/$pkgname
}
