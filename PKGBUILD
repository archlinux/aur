pkgname=blood-lang
pkgver=0.0.30
pkgrel=2
# The Blood compiler is written in Blood. This is the release that upstream pins
# in .github/release/seed.json to compile pkgver. The package does not install it.
_seedver=0.0.29
pkgdesc="Stupidly fast language for building anything"
arch=('x86_64')
url="https://github.com/anomalyco/blood"
license=('MIT')
depends=('clang' 'glibc')
optdepends=(
  'git: Git package dependencies'
  'lld: WebAssembly builds and link-time optimization'
  'perf: profiling with blood profile'
  'samply: profiling with blood profile'
)
conflicts=('blood-lang-git' 'blood-lang-bin' 'blood-bin')
# The standard library store is sealed to the exact bytes of the compiler.
options=('!strip' '!debug')
source=(
  "${url}/archive/refs/tags/v${pkgver}.tar.gz"
  "${url}/releases/download/v${_seedver}/blood-${_seedver}-linux-x86_64.tar.gz"
)
sha256sums=('29e0f3b40f6ef090eb334f1909a25c95c7194065a64277b2a367e8b742040b26'
            '9b79537d6096747979ea1d63d92a14aacd4a041ab8e1b4c6e8e74329ab421083')

prepare() {
  # Stop if the seed is not the file that upstream pins for this release.
  grep -qF "${sha256sums[1]}" "blood-${pkgver}/.github/release/seed.json"
}

build() {
  cd "blood-${pkgver}"
  export HOME="${srcdir}/home" XDG_CACHE_HOME="${srcdir}/home/.cache" XDG_STATE_HOME="${srcdir}/home/.local/state"
  export BLOOD_STD_STORE=0 BLOOD_OBJ_CACHE="${BLOOD_OBJ_CACHE:-0}"
  local out="${srcdir}/out"
  mkdir -p "$HOME" "$out"

  sh tools/stage-bootstrap-ws.sh "${srcdir}/compiler" .
  cd "${srcdir}/compiler"
  "${srcdir}/blood" --db "${srcdir}/compiler-db" build ${BLOOD_BUILD_FLAGS} blood.drive.main -o "${out}/blood"
  # Seal the store only after the compiler has its final bytes.
  if [[ "${BLOOD_BUILD_FLAGS:-}" != --dev ]]; then
    strip --strip-all "${out}/blood"
  fi
  "${out}/blood" build --std-store "${out}/std-store"

  mkdir -p "${srcdir}/dev/pkg" "${srcdir}/dev/apps"
  cd "${srcdir}/dev"
  cp -a "../blood-${pkgver}/std" .
  cp -a "../blood-${pkgver}/pkg/"{binfmt,tar} pkg/
  cp -a "../blood-${pkgver}/apps/bdev" apps/
  echo 'Workspace { members: ["std", "pkg/binfmt", "pkg/tar", "apps/bdev"] }' > workspace.blood
  "${out}/blood" --db "${srcdir}/dev-db" build ${BLOOD_BUILD_FLAGS} bdev.main -o "${out}/blood-dev"
  if [[ "${BLOOD_BUILD_FLAGS:-}" != --dev ]]; then
    strip --strip-all "${out}/blood-dev"
  fi

  cd "${srcdir}/blood-${pkgver}"
  sh tools/stage-compiler-share.sh --stage --root . --version "$pkgver" \
    --bdev "${out}/blood-dev" --share-out "${out}/share" --readme-out "${out}/README.md"
  # Without the previous release, upstream's script writes a false "initial release" note.
  rm "${out}/share/migrations/api-diff.txt"
}

check() {
  export HOME="${srcdir}/home" XDG_CACHE_HOME="${srcdir}/home/.cache" XDG_STATE_HOME="${srcdir}/home/.local/state"
  # Test with the packaged standard library, which build() turns off.
  unset BLOOD_STD_STORE
  rm -rf hello
  out/blood new hello
  cd hello
  ../out/blood test
  ../out/blood run
}

package() {
  install -d "${pkgdir}/usr/bin" "${pkgdir}/usr/lib/blood"
  cp -r --preserve=mode,timestamps out/{blood,blood-dev,std-store,share} "${pkgdir}/usr/lib/blood/"
  chmod -R u+rwX,go+rX,go-w "${pkgdir}/usr/lib/blood"
  ln -s ../lib/blood/blood ../lib/blood/blood-dev "${pkgdir}/usr/bin/"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
    "blood-${pkgver}/"{LICENSE,UNICODE-LICENSE.txt,THIRD-PARTY-NOTICES.md}
}
