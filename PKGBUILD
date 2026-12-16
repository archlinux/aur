# Maintainer: Sasha Marie te Rehorst <sasha.marieterehorst@gmail.com>
# Contributor: pngdeity <pngdeity@tutanota.com>
# Contributor: robertfoster <morf3089@gmail.com>
_pkgname=opencode

pkgname=${_pkgname}-git
_githubname=anomalyco/opencode
pkgver=2.5.1.r5850.gb28cbdd
pkgrel=1
pkgdesc="The open source coding agent"
url="https://github.com/${_githubname}"
arch=(aarch64 x86_64)
license=(MIT)
provides=("$_pkgname")
conflicts=("$_pkgname")
depends=(curl fzf git glibc icu ripgrep)
makedepends=(bun git)
optdepends=('wl-clipboard: clipboard support on Wayland'
            'xclip: clipboard support on X11')
options=('!debug' '!strip')
source=(
  "$_pkgname::git+${url}.git#branch=dev"
  # Live AI model catalog from models.dev — embedded at build time so
  # opencode can display available models without runtime network access.
  'models.dev-api.json::https://models.dev/api.json'
)
sha256sums=('SKIP'
            'SKIP')

_target_arch() {
  case "${CARCH}" in
    'x86_64')
      printf 'linux-x64-baseline\n'
      ;;
    'aarch64')
      printf 'linux-arm64\n'
      ;;
    *)
      printf 'Unsupported architecture: %s\n' "${CARCH}" >&2
      return 1
      ;;
  esac
}

pkgver() {
  cd "$_pkgname"
  git fetch --quiet --tags origin 2>/dev/null || true
  local version tag base rev hash

  version=$(sed -n 's/^[[:space:]]*"version": "\([^"]*\)",$/\1/p' package.json | head -n1)
  tag="v${version}"
  base=$(git merge-base HEAD "${tag}")
  rev=$(git rev-list --count "${base}..HEAD")
  hash=$(git rev-parse --short=7 HEAD)

  printf '%s.r%s.g%s\n' "${version}" "${rev}" "${hash}"
}

prepare() {
  cd "$_pkgname"
  bun install --frozen-lockfile --ignore-scripts
}

build() {
  cd "$_pkgname/packages/cli"
  OPENCODE_VERSION=$pkgver \
  OPENCODE_MODELS_SNAPSHOT="${srcdir}/models.dev-api.json" \
  OPENCODE_TARGET=$(_target_arch) \
    bun run script/build.ts --skip-install --skip-web-ui
}

check() {
  cd "$_pkgname/packages/cli"

  # Tests currently fail due to https://github.com/oven-sh/bun/issues/30014
  # Revisit once the bug is fixed.
  #
  # export GIT_CONFIG_GLOBAL=$PWD/gitconfig
  # git config --global user.email "builduser@archlinux.org"
  # git config --global user.name "Build User"
  # bun test --timeout=20000 --parallel
}

package() {
  local target

  cd "$_pkgname"
  target="$(_target_arch)"

  install -Dm755 \
    "packages/cli/dist/cli-${target}/bin/opencode" \
    "${pkgdir}/usr/bin/opencode"

  SHELL=/bin/bash "${pkgdir}/usr/bin/opencode" completion \
    | install -Dm644 /dev/stdin "${pkgdir}/usr/share/bash-completion/completions/opencode"
  SHELL=/bin/zsh "${pkgdir}/usr/bin/opencode" completion \
    | install -Dm644 /dev/stdin "${pkgdir}/usr/share/zsh/site-functions/_opencode"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
