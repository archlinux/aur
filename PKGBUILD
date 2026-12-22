# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=pi-ext-pretty-bash
pkgver=1.0.21
pkgrel=1
pkgdesc='Syntax-colored Bash commands and rich result displays for the Pi coding agent'
arch=('any')
url='https://github.com/giladbarnea/pi-pretty-bash'
license=('MIT')
makedepends=('npm')
install="${pkgname}.install"

_pi_pkgroot=/usr/share/pi/extensions
_piname=pi-pretty-bash
_npmname=@giladbarnea/pi-pretty-bash
_tarball=pi-pretty-bash

source=("${_tarball}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/${_tarball}-${pkgver}.tgz")
sha256sums=('9af997f414902e4a1e170eb340e89d06b3cb7661ceccc11f939d19b830d60cad')

latestver() {
  curl -fsSL "https://registry.npmjs.org/${_npmname}/latest" | jq -r '.version'
}

prepare() {
  cd "${srcdir}/package"
  # The three dependencies are pure JavaScript and WebAssembly (shfmt and
  # tree-sitter arrive as .wasm), so nothing here is architecture-bound. The
  # @earendil-works/pi-* peers come from the Pi process.
  npm install --omit=dev --omit=peer --ignore-scripts --no-audit --no-fund
}

package() {
  install -dm755 "${pkgdir}${_pi_pkgroot}"
  cp -a --no-preserve=ownership "${srcdir}/package" "${pkgdir}${_pi_pkgroot}/${_piname}"
  local nm="${pkgdir}${_pi_pkgroot}/${_piname}/node_modules"
  rm -f "$nm/.package-lock.json"
  # Omitting peers does not keep the peers' own dependencies out of the tree: npm
  # resolves @earendil-works/pi-coding-agent's dependencies and installs them as
  # ordinary packages (marked, marked-cjk-friendly, get-east-asian-width). Pi
  # supplies the host packages, and a second marked would be a second lexer next
  # to the one pi-tui ships, so nothing outside the declared dependency closure
  # may ship. The closure is walked rather than listed, so a new upstream
  # dependency is kept automatically.
  node -e '
const fs = require("fs"), path = require("path");
const root = process.argv[1], nm = path.join(root, "node_modules");
const manifest = JSON.parse(fs.readFileSync(path.join(root, "package.json"), "utf8"));
const keep = new Set();
const visit = (name) => {
  if (keep.has(name)) return;
  const dir = path.join(nm, name);
  if (!fs.existsSync(path.join(dir, "package.json"))) return;
  keep.add(name);
  const dep = JSON.parse(fs.readFileSync(path.join(dir, "package.json"), "utf8"));
  for (const child of Object.keys({ ...dep.dependencies, ...dep.optionalDependencies })) visit(child);
};
for (const dep of Object.keys(manifest.dependencies ?? {})) visit(dep);
for (const entry of fs.readdirSync(nm)) {
  if (entry.startsWith(".")) continue;
  const dir = path.join(nm, entry);
  const names = entry.startsWith("@") ? fs.readdirSync(dir).map((sub) => `${entry}/${sub}`) : [entry];
  for (const name of names) {
    if (keep.has(name)) continue;
    fs.rmSync(path.join(nm, name), { recursive: true, force: true });
    console.log(`pruned ${name}`);
  }
  if (entry.startsWith("@") && fs.readdirSync(dir).length === 0) fs.rmdirSync(dir);
}
const missing = [...keep].filter((name) => !fs.existsSync(path.join(nm, name)));
if (missing.length > 0) { console.error(`missing ${missing.join(" ")}`); process.exit(1); }
console.log(`kept ${[...keep].sort().join(" ")}`);
' "${pkgdir}${_pi_pkgroot}/${_piname}"
  # Pruning leaves npm's .bin shims pointing at paths the package no longer
  # contains, and makepkg and pacman both accept a dangling symlink silently.
  find "$nm/.bin" -xtype l -delete 2>/dev/null || true
  rmdir "$nm/.bin" 2>/dev/null || true
  install -Dm644 "${srcdir}/package/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
