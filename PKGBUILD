# Maintainer: Monjaris <ziyanovruzlu750@gmail.com>
pkgname=github-linguist-git
_pkgname=linguist
_charlock_ver=0.7.9
pkgver=9.8.2.r0.g0000000
pkgrel=1
pkgdesc="GitHub's language detection library and command-line tool"
arch=('x86_64' 'aarch64')
url="https://github.com/github-linguist/linguist"
license=('MIT')
depends=(
  'gcc-libs'
  'icu'
  'ruby'
  'ruby-mini_mime'
  'ruby-rugged'
)
makedepends=(
  'git'
  'pkgconf'
  'ruby'
  'zlib'
)
provides=('github-linguist')
conflicts=('github-linguist')
options=('!debug' '!emptydirs')
source=(
  "${_pkgname}::git+${url}.git"
  "charlock_holmes-${_charlock_ver}.gem::https://rubygems.org/downloads/charlock_holmes-${_charlock_ver}.gem"
)
sha256sums=('SKIP'
            'b49e8a11ce1921e2c5b65511bb864ae51720ce9bd1c336ccf0e89e6c8ae62db0')

pkgver() {
  cd "${srcdir}/${_pkgname}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "${srcdir}/${_pkgname}"

  # Build the native tokenizer extension required to generate samples_data.rb
  (cd ext/linguist && ruby extconf.rb && make)
  install -Dm755 ext/linguist/linguist.so lib/linguist/linguist.so

  # Generate classifier training data (upstream: `rake samples`)
  ruby -Ilib -rlinguist/samples -rpp \
    -e 'File.write("lib/linguist/samples_data.rb", "#frozen_string_literal: true\nDATA = #{PP.pp(Linguist::Samples.data, +"")}")'

  # Generate languages cache (upstream: `rake build_gem`)
  ruby -ryaml -rpp \
    -e 'File.write("lib/linguist/languages_data.rb", "#frozen_string_literal: true\nDATA = #{PP.pp(YAML.load_file("lib/linguist/languages.yml"), +"")}")'

  gem build github-linguist.gemspec
}

package() {
  local _gemdir
  _gemdir="$(ruby -rrubygems -e 'puts Gem.default_dir')"

  # charlock_holmes is not packaged in the Arch repos, so bundle it alongside
  gem install \
    --local \
    --no-document \
    --ignore-dependencies \
    --no-user-install \
    --install-dir "${pkgdir}${_gemdir}" \
    --bindir "${pkgdir}/usr/bin" \
    "${srcdir}/charlock_holmes-${_charlock_ver}.gem" \
    "${srcdir}/${_pkgname}"/github-linguist-*.gem

  rm -rf "${pkgdir}${_gemdir}/cache"
  find "${pkgdir}${_gemdir}/extensions" -type f \
    \( -name 'mkmf.log' -o -name 'gem_make.out' \) -delete

  install -Dm644 "${srcdir}/${_pkgname}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
