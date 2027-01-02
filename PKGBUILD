# Maintainer: Ismet Togay <ismet.togay at gmail dot com>
# Contributor: AlphaJack <alphajack at tuta dot io>
# Contributor: Paramjit Singh <contact at paramjit dot org>
# Contributor: George Rawlinson <george at rawlinson dot net dot nz>
# Contributor: Mattias Andersson <contact at stablemate dot se>

pkgname=playwright
pkgver=1.66.1
pkgrel=2
pkgdesc='Node.js library to automate Chromium, Firefox and WebKit with a single API'
arch=('any')
url='https://playwright.dev'
# Playwright itself is Apache-2.0, the rest covers the npm packages bundled into it
license=('Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND BlueOak-1.0.0 AND CC-BY-4.0 AND ISC AND MIT')
depends=(
  'bash'
  'nodejs>=20'
)
# The "downloaded" entries are runtime libraries of the browsers fetched by "playwright
# install". WebKit needs older library versions because Arch gets the Ubuntu 24.04 build.
optdepends=(
  'git: --only-changed and commit details in test reports'
  'ttf-liberation: metric-compatible replacements for Arial, Times and Courier'
  'xdg-utils: show recordings in the file manager from the dashboard'
  'xorg-server-xvfb: run headed browsers on a virtual display'
  'alsa-lib: downloaded Chromium and Firefox'
  'gtk3: downloaded Chromium and Firefox'
  'nss: downloaded Chromium'
  'icu74: downloaded WebKit'
  'libxml2-legacy: downloaded WebKit'
  'openssl-3: downloaded WebKit'
  'opus: downloaded WebKit'
  'webkitgtk-6.0: remaining libraries of the downloaded WebKit'
  'x264: downloaded WebKit'
)
conflicts=('python-playwright') # /usr/bin/playwright
source=(
  "https://registry.npmjs.org/playwright/-/playwright-$pkgver.tgz"
  "https://registry.npmjs.org/playwright-core/-/playwright-core-$pkgver.tgz"
)
# Both archives unpack to "package/"
noextract=("${source[@]##*/}")
# Same digests as dist.integrity in the npm registry
sha512sums=('75cf49322d6650f4e7d2534a9312d940115b155de9536c498e308ac7a98d8b6d22a48237e968d61ac7fe621fc9ec7acbe5dc65e10b51dc6f3dd8afc52da6cc3f'
            '94fe5e7c097e8185a29c0c58e7bc3d366af1f38286e714f1c0d90ca7ec328041555c72cb8d222856a46a5b40e02652dc4ddaf8a8e2a3ca2c8c6f7b4b1f124102')

# The published packages are prebuilt, have no install scripts and depend only on each
# other, so "npm install" would merely unpack them. check() fails if that ever changes,
# or if upstream requires another Node.js version than depends does.
prepare() {
  rm -rf node_modules
  local _module
  for _module in playwright playwright-core; do
    mkdir -p "node_modules/$_module"
    bsdtar -xf "$_module-$pkgver.tgz" --strip-components=1 -C "node_modules/$_module"
  done
}

check() {
  # The test runner caches transpiled tests in TMPDIR
  local -x HOME="$srcdir/check" TMPDIR="$srcdir/check"
  rm -rf "$HOME"
  mkdir -p "$HOME"

  node - "$pkgver" "${depends[1]}" <<'EOF'
const assert = require('node:assert');
const [version, nodejs] = process.argv.slice(2);
const expected = { 'playwright': { 'playwright-core': version }, 'playwright-core': {} };
for (const [name, dependencies] of Object.entries(expected)) {
  const pkg = require(`./node_modules/${name}/package.json`);
  assert.strictEqual(pkg.version, version);
  assert.strictEqual(`nodejs${pkg.engines.node}`, nodejs);
  assert.deepStrictEqual({ ...pkg.dependencies, ...pkg.optionalDependencies }, dependencies);
  for (const script of ['preinstall', 'install', 'postinstall'])
    assert.ok(!pkg.scripts?.[script], `${name} has a ${script} script`);
}
EOF

  # Upstream's test suite needs the git repository and downloaded browsers, so run
  # a browserless test through the packaged test runner instead.
  cat > "$HOME/smoke.spec.ts" <<'EOF'
import { test, expect, chromium, firefox, webkit } from 'playwright/test';
test('smoke', () => {
  const names: string[] = [chromium, firefox, webkit].map(type => type.name());
  expect(names).toEqual(['chromium', 'firefox', 'webkit']);
});
EOF
  [[ $(node node_modules/playwright/cli.js --version) == "Version $pkgver" ]]
  node node_modules/playwright/cli.js test --config "$HOME" --reporter line
}

package() {
  local _modules="$pkgdir/usr/lib/node_modules" _module
  install -d "$_modules" "$pkgdir/usr/bin" "$pkgdir/usr/share/licenses/$pkgname"
  cp -R --no-preserve=ownership node_modules/playwright{,-core} "$_modules/"

  for _module in playwright playwright-core; do
    ln -s "../lib/node_modules/$_module/cli.js" "$pkgdir/usr/bin/$_module"
  done

  # Upstream puts the licenses of bundled npm packages into *.LICENSE files next to each bundle
  ln -s ../../../lib/node_modules/playwright-core/{LICENSE,NOTICE} \
    "$pkgdir/usr/share/licenses/$pkgname/"
  find "$_modules" -name '*.LICENSE' \
    -exec ln -sr -t "$pkgdir/usr/share/licenses/$pkgname/" {} +
}
