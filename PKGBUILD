# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=pi-ext-better-render
pkgver=0.6.0
pkgrel=1
pkgdesc='Streaming-first rich Markdown, code and math rendering for the Pi coding agent TUI'
arch=('x86_64')
url='https://github.com/JeffeyChou/pi-better-render'
license=('MIT')
depends=('libgcc')
makedepends=('npm')
optdepends=('noto-fonts-cjk: CJK text inside formulas, instead of downloading Noto Sans SC/KR on first use'
            'texlive-bin: TeX fallback (latex and dvipng) for formulas MathJax rejects'
            'tectonic: alternative TeX fallback engine'
            'poppler: pdftocairo, required by the tectonic fallback'
            'npm: Mermaid diagrams, whose renderer is installed on first use')
install="${pkgname}.install"
# The extension carries @resvg/resvg-js's prebuilt addon, which is the package's
# only ELF, so the package is architecture-bound rather than arch-independent.
# That addon is already stripped upstream: makepkg's strip would rewrite its ELF
# container without removing anything, and a debug split could hold nothing but a
# stub for somebody else's binary.
options=('!strip' '!debug')

_pi_pkgroot=/usr/share/pi/extensions
_piname=pi-better-render
_npmname=pi-better-render

source=("${_npmname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/${_npmname}-${pkgver}.tgz")
sha256sums=('8b31f1f3b7c271fa4b8eef322598496e20053d251c8af166efc979985d2b8550')

latestver() {
  curl -fsSL "https://registry.npmjs.org/${_npmname}/latest" | jq -r '.version'
}

prepare() {
  cd "${srcdir}/package"
  # @resvg/resvg-js is the only runtime dependency; its native payload arrives as a
  # platform optionalDependency, so exactly the matching one is resolved here.
  npm install --omit=dev --omit=peer --ignore-scripts --no-audit --no-fund
}

package() {
  install -dm755 "${pkgdir}${_pi_pkgroot}"
  cp -a --no-preserve=ownership "${srcdir}/package" "${pkgdir}${_pi_pkgroot}/${_piname}"
  local nm="${pkgdir}${_pi_pkgroot}/${_piname}/node_modules"
  rm -f "$nm/.package-lock.json"
  # Omitting peers does not keep the peers' own dependencies out of the tree: npm
  # resolves @earendil-works/pi-coding-agent's dependencies and installs them as
  # ordinary packages (marked, marked-cjk-friendly, get-east-asian-width, ...).
  # Pi supplies the host packages, and a second copy of marked would be a second
  # lexer instance next to the one pi-tui ships, so nothing outside the declared
  # dependency closure may ship. The closure is walked rather than listed, so a
  # new upstream dependency is kept automatically.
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
console.log(`kept ${[...keep].sort().join(" ")}`);
' "${pkgdir}${_pi_pkgroot}/${_piname}"
  # Pruning leaves npm's .bin shims pointing at paths the package no longer
  # contains, and makepkg and pacman both accept a dangling symlink silently.
  find "$nm/.bin" -xtype l -delete 2>/dev/null || true
  rmdir "$nm/.bin" 2>/dev/null || true
  # The addon is resolved at runtime, so a missing platform package would only
  # surface as a broken formula render. Loading it here makes that a build error.
  node -e 'const { Resvg } = require(process.argv[1]); const png = new Resvg("<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"10\" height=\"10\"><rect width=\"10\" height=\"10\"/></svg>").render().asPng(); if (png.length === 0) process.exit(1);' "$nm/@resvg/resvg-js"
  install -Dm644 "${srcdir}/package/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
