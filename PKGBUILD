# Maintainer: agony <27015 at riseup dot net>

pkgname=docmd-git
pkgver=r1922.52a79b6
pkgrel=1
pkgdesc='Documentation generator that builds a website, search and AI context from Markdown (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/docmd-io/docmd'
license=('MIT')
depends=('nodejs')
makedepends=('git' 'jq' 'npm' 'pnpm')
optdepends=('git: page history and edit dates'
            'lsof: stop a server by its port'
            'npm: install plugins, templates and the live editor'
            'python: Python engine')
provides=('docmd')
conflicts=('docmd')
source=("docmd::git+${url}.git")
sha256sums=('SKIP')

_pnpm_env() {
  export HOME="${srcdir}/home"
  export pnpm_config_pm_on_fail=ignore
  export pnpm_config_update_notifier=false
  export pnpm_config_store_dir="${srcdir}/pnpm-store"
  export pnpm_config_cache_dir="${srcdir}/pnpm-cache"
  export pnpm_config_state_dir="${srcdir}/pnpm-state"
  export pnpm_config_minimum_release_age_exclude='["aiplug", "docmd-*", "embed-lite", "lite-*"]'
  mkdir -p "${HOME}"
}

pkgver() {
  cd docmd
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd docmd
  _pnpm_env
  printf '\noverrides: %s\n' "$(jq -c .pnpm.overrides package.json)" >> pnpm-workspace.yaml
  pnpm install --frozen-lockfile --ignore-scripts
}

build() {
  cd docmd
  _pnpm_env
  pnpm -r --filter '!@docmd/engine-rust-binaries' run build
  pnpm --filter @docmd/core deploy --prod --legacy --ignore-scripts "${srcdir}/deploy"
}

check() {
  cd docmd
  _pnpm_env
  # The full suite also installs plugins from the npm registry.
  node tests/runner.js --only=exit-codes,utils,security,features
}

package() {
  install -d "${pkgdir}/usr/lib/node_modules/@docmd" "${pkgdir}/usr/bin"
  cp -R deploy "${pkgdir}/usr/lib/node_modules/@docmd/core"
  rm "${pkgdir}/usr/lib/node_modules/@docmd/core/node_modules/.modules.yaml"
  ln -s ../lib/node_modules/@docmd/core/dist/bin/docmd.js "${pkgdir}/usr/bin/docmd"
  ln -s core/node_modules/@docmd/ui "${pkgdir}/usr/lib/node_modules/@docmd/ui"
  cd docmd
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
