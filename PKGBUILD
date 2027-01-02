# Maintainer: marmis <tiagodepalves@gmail.com>
# Contributor: "marmis" Tiago de Paula <tiagodepalves@gmail.com>

pkgname=hunk
pkgdesc='Terminal diffs for humans and agents'
pkgver=0.27.0
pkgrel=3
url='https://www.hunk.dev/'
arch=(aarch64 x86_64)
license=('MIT')
checkdepends=('git')
makedepends=('bun')
depends=('glibc' 'icu')
provides=('hunkdiff')
options=(!strip !debug)
source=("${pkgname}-v${pkgver}.tar.gz::https://github.com/modem-dev/hunk/archive/refs/tags/v${pkgver/_/-}.tar.gz"
        'hunk-embed-envs.patch')
b2sums=('05e2992bd04672f17939e0c3bc33795875ceeb76518ba3eacf17f90623a129382dda62d6731eaf4e038e7909106dd502017a93a1826acf146af41bd4a443b20f'
        'ae94f51a15b2b8a3910fff27b094f4bed0e8e56150b3958612674c307a89fc2e61bf960f45861dc4e6f3890f648ab731ab9ba7d5ece64516df7fb81e185795fd')

_install_dir=/usr/lib/hunkdiff
_skills=(review extensions)

prepare() {
  cd "${pkgname}-${pkgver/_/-}"

  patch -t -Np1 -i ../hunk-embed-envs.patch

  cat > build-web-archive.mts << EOF
import { buildEmbeddedWebArchive } from './scripts/build/build-bin.ts';

const { archivePath } = await buildEmbeddedWebArchive('dist/web');
console.log(archivePath);
EOF

  bun install \
    --frozen-lockfile \
    --ignore-scripts
}

build() {
  cd "${pkgname}-${pkgver/_/-}"

  local web_archive
  web_archive="$(bun run build-web-archive.mts)"

  export HUNK_INSTALL_DIR="${_install_dir}"
  export HUNK_INSTALL_SOURCE=pacman
  bun build \
    --production \
    --define 'process.env.NODE_ENV="production"' \
    --compile \
    --target bun \
    --format esm \
    --compile-executable-path /usr/bin/bun \
    --outfile packages/hunk/dist/hunk \
    --sourcemap \
    --bytecode \
    --minify \
    --no-compile-autoload-bunfig \
    --no-compile-autoload-dotenv \
    --env 'HUNK_INSTALL_*' \
    --asset "${web_archive}" \
    packages/hunk/src/main.tsx \
    packages/hunk/src/highlightWorkerEntry.ts

  packages/hunk/dist/hunk completion bash > completions.bash
  packages/hunk/dist/hunk completion zsh > completions.zsh
}

check() {
  cd "${pkgname}-${pkgver/_/-}"

  local HUNK_TEST_EXECUTABLE=packages/hunk/dist/hunk

  # based on https://github.com/modem-dev/hunk/blob/v0.27.0/scripts/packaging/smoke-prebuilt-install.ts
  local help version skill skillPath update

  echo -n 'HELP = '
  help=$("${HUNK_TEST_EXECUTABLE}" --help)
  grep -F 'Usage: hunk' <<< "${help}"

  echo -n 'VERSION = '
  version=$("${HUNK_TEST_EXECUTABLE}" --version)
  grep -F "${pkgver/_/-}" <<< "${version}"

  for skill in "${_skills[@]}"; do
    echo -n 'SKILL = '
    skillPath=$("${HUNK_TEST_EXECUTABLE}" skill path "${skill}")
    grep -E 'skills/hunk-.*/SKILL\.md$' <<< "${skillPath}"
  done

  echo -n 'UPDATE = '
  update=$("${HUNK_TEST_EXECUTABLE}" update || true)
  grep -F pacman <<< "${update}"

  # the upstream issue #1127 that is checked here cannot be reproduced on Bun 1.5.0
  sed -i -E 's/compiledLinuxTest\(("names the temp directory when the UI library cannot be unpacked")/test.skip(\1/' \
    test/cli/compiled-headless-native-lib.test.ts

  export HUNK_TEST_EXECUTABLE
  bun test \
    test/cli/compiled-headless-native-lib.test.ts \
    test/pty/dialog-first-open-integration.test.ts \
    test/pty/highlighting.test.ts \
    test/pty/jump-frames-integration.test.ts \
    test/pty/watch.test.ts \
    test/web/review-notes.e2e.ts
}

package() {
  cd "${pkgname}-${pkgver/_/-}"

  local hunk_install_dir="${pkgdir}${_install_dir}"

  install -vD -t "${hunk_install_dir}/" -m755 packages/hunk/dist/hunk
  install -vd "${pkgdir}/usr/bin"
  ln -v -ft "${pkgdir}/usr/bin/" -sr "${hunk_install_dir}/hunk"

  local skill
  for skill in "${_skills[@]}"; do
    install -vD -t "${hunk_install_dir}/skills/hunk-${skill}/" \
      -m644 "packages/hunk/skills/hunk-${skill}/SKILL.md"
  done

  install -vD -m6444 completions.bash -T "${pkgdir}/usr/share/bash-completion/completions/hunk"
  install -vD -m6444 completions.zsh -T "${pkgdir}/usr/share/zsh/site-functions/_hunk"

  install -vD -t "${pkgdir}/usr/share/licenses/${pkgname}/" -m644 LICENSE
}
