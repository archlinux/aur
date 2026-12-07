# Maintainer: Rubin Simons <me@rubin55.org>

_gemname=rubocop-yard
pkgname=ruby-$_gemname
pkgver=1.5.0
pkgrel=1
pkgdesc="A RuboCop plugin to check YARDoc format"
arch=(any)
url="https://github.com/ksss/rubocop-yard"
license=(MIT)
depends=(
  ruby
  ruby-lint_roller
  ruby-rubocop
  'ruby-yard>=0.9.44'
)
makedepends=(
  ruby-rdoc
)
checkdepends=(
  ruby-rake
  ruby-rspec
  ruby-rubocop-rspec
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('fe4168f0a474d8745ba50248a2a6968943167d43e170b5dadf83db78c7996a36')
b2sums=('c84649f04292461ec0b1fbefab58088ab65f77d04db0fbf8d3b4e3dfe0cabcc9fc467c332cfbdc5da25fdffaeeb92423eae3800d7ac7b6abaa7289532ecfaa23')

prepare() {
  cd "${_gemname}-${pkgver}"

  # Load plugin default config in tests so SupportedStyles is available.
  sed --in-place "/require_relative '..\/lib\/rubocop-yard'/a \\
require 'yaml'\n\
plugin_config = YAML.safe_load_file(File.expand_path('../config/default.yml', __dir__))\n\
plugin_config.each do |cop_name, config|\n\
  existing = RuboCop::ConfigLoader.default_configuration[cop_name] || {}\n\
  RuboCop::ConfigLoader.default_configuration[cop_name] = existing.merge(config)\n\
end" spec/spec_helper.rb

  # Skip specs that need yard 0.9.46 type syntax, extra has 0.9.45.
  # TODO: Remove when ruby-yard 0.9.46 or later is in extra.
  cat >> spec/spec_helper.rb <<'EOF'

RSpec.configure do |config|
  config.filter_run_excluding full_description: Regexp.union(
    'CollectionStyle when EnforcedStyle is long autocorrects only the collection name, keeping union spelling',
    'CollectionStyle when EnforcedStyle is short drops names from grouped and union types',
    'CollectionStyle when EnforcedStyle is short autocorrects only the collection name, keeping union spelling',
    'CollectionStyle when EnforcedStyle is short rewrites nested Hash<K, V> keeping K and V as written',
    'CollectionType when EnforcedStyle is long keeps grouped and intersection types when autocorrecting',
    'CollectionType when EnforcedStyle is long corrects only the offending collection, inside groups and alongside other types',
    'CollectionType when EnforcedStyle is long does not register an offense for correct syntax',
    'CollectionType when EnforcedStyle is short corrects only the offending collection, inside groups and alongside other types',
    'TagTypeSyntax does not register an offense for valid syntax',
    'TagTypeSyntax marks the whole type list when it contains a group'
  )
end
EOF
}

build() {
  local _gemdir
  _gemdir="$(gem env gemdir)"
  cd "${_gemname}-${pkgver}"

  gem build "${_gemname}.gemspec"

  gem install \
    --local \
    --verbose \
    --ignore-dependencies \
    --no-user-install \
    --install-dir "tmp_install/${_gemdir}" \
    --bindir "tmp_install/usr/bin" \
    "${_gemname}-${pkgver}.gem"

  # Remove unreproducible files.
  rm --force --recursive --verbose \
    "tmp_install/${_gemdir}/cache/" \
    "tmp_install/${_gemdir}/gems/${_gemname}-${pkgver}/vendor/" \
    "tmp_install/${_gemdir}/doc/${_gemname}-${pkgver}/ri/ext/"

  find "tmp_install/${_gemdir}/gems/" \
    -type f \
    \( \
      -iname "*.o" -o \
      -iname "*.c" -o \
      -iname "*.so" -o \
      -iname "*.time" -o \
      -iname "gem.build_complete" -o \
      -iname "Makefile" \
    \) \
    -delete

  find "tmp_install/${_gemdir}/extensions/" \
    -type f \
    \( \
      -iname "mkmf.log" -o \
      -iname "gem_make.out" \
    \) \
    -delete
}

check() {
  local _gemdir="$(gem env gemdir)"
  cd "${_gemname}-${pkgver}"

  GEM_HOME="tmp_install/${_gemdir}" GEM_PATH="tmp_install/${_gemdir}:${_gemdir}" rspec
}

package() {
  cd "${_gemname}-${pkgver}"

  cp --archive --verbose tmp_install/* "${pkgdir}"

  install --verbose -D --mode=0644 LICENSE.txt --target-directory "${pkgdir}/usr/share/licenses/${pkgname}"
  install --verbose -D --mode=0644 README.md CHANGELOG.md --target-directory "${pkgdir}/usr/share/doc/${pkgname}"
}

# vim: tabstop=2 shiftwidth=2 expandtab:
