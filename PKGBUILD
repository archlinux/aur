# Maintainer: CosmicPredator <cosmicpredator@proton.me>
pkgname=chibi-cli-git
_pkgname=chibi-cli
pkgver=0.0.0.r7.g9ddfec3
pkgrel=1
pkgdesc='Chibi for AniList - Git but for your anime lists (upstream Git).'
arch=('x86_64')
url='https://chibi-cli.pages.dev/'
license=('GPL3')
depends=('glibc')
makedepends=('git' 'go>=1.23')
provides=('chibi')
conflicts=('chibi' 'chibi-cli-bin')
options=('!debug')
_git_url='https://github.com/CosmicPredator/chibi-cli.git'
_branch='main'
source=("${_pkgname}::git+${_git_url}#branch=${_branch}")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_pkgname}"

  local latest_tag commit_count short_hash
  latest_tag=$(git describe --tags --abbrev=0 --match='v[0-9]*' 2>/dev/null || true)
  if [[ -n "${latest_tag}" ]]; then
    latest_tag=${latest_tag#v}
    commit_count=$(git rev-list "v${latest_tag}..HEAD" --count)
  else
    latest_tag='0.0.0'
    commit_count=$(git rev-list HEAD --count)
  fi
  short_hash=$(git rev-parse --short=7 HEAD)

  printf '%s.r%s.g%s\n' "${latest_tag}" "${commit_count}" "${short_hash}"
}

build() {
  cd "${srcdir}/${_pkgname}"

  CGO_ENABLED=0 GOOS=linux GOARCH=amd64 \
    go build -buildvcs=false \
      -ldflags="-s -w -X github.com/CosmicPredator/chibi/internal/version.Version=v${pkgver}" \
      -o chibi ./cmd/chibi
}

package() {
  cd "${srcdir}/${_pkgname}"

  install -Dm755 chibi "${pkgdir}/usr/bin/chibi"
  install -Dm644 man/chibi.1 "${pkgdir}/usr/share/man/man1/chibi.1"
}
