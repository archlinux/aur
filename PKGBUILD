# Maintainer: Brad Arrington <bradla8@yahoo.com>

pkgbase=ruby4
pkgname=(
  ruby4
  ruby4-docs
  ruby4-default-gems
  ruby4-bundled-gems
  ruby4-stdlib
)
pkgver=4.1.0
pkgrel=1
pkgdesc='An object-oriented language for quick and easy programming'
url='https://www.ruby-lang.org/en/'
arch=(x86_64)
license=(BSD-2-Clause)
makedepends=(
  doxygen
  libgcc
  gdbm
  glibc
  gmp
  graphviz
  libffi
  libxcrypt
  libyaml
  openssl
  readline
  rust
  tk
  zlib
)
checkdepends=(
  procps-ng
)
options=('!emptydirs')
source=(
  "https://cache.ruby-lang.org/pub/ruby/${pkgver:0:3}/ruby-${pkgver}.tar.xz"
)
sha512sums=('c6d9370b576ac9e0481271c033ad1022e0ef323ae6becd2f202aa72b383d60d606faf9f993cd7f6775d63718b1ed39327d674084e73ff8a44bf27738a2692dcd')
b2sums=('7a35f3b194c478d02a6380339012bdef314b7d40b0da9eea2cb8eb18b6939e0bdb0a1944f9dfad5c4e8597c4a827aaf086e62fd1a3658efb966d6bc95b68b222')

_bootstrap=1
_rubyver="${pkgver:0:3}.0"
_bundled_gems=(
  abbrev
  base64
  benchmark
  bigdecimal
  csv
  debug
  drb
  fiddle
  getoptlong
  irb
  logger
  matrix
  minitest
  mutex_m
  net-imap
  net-smtp
  nkf
  observer
  ostruct
  power_assert
  prime
  prism
  pstore
  racc
  rake
  rbs
  rdoc
  readline
  reline
  repl_type_completor
  resolv-replace
  rexml
  rinda
  rss
  test-unit
  tsort
  syslog
  typeprof
)
_bundled_gems_bins=(
  irb
  racc
  rake
  rbs
  rdbg
  rdoc
  ri
  typeprof
)
_default_gems=(
  cgi
  date
  delegate
  did_you_mean
  digest
  english
  error_highlight
  etc
  fcntl
  fileutils
  find
  forwardable
  io-console
  io-nonblock
  io-wait
  ipaddr
  json
  net-http
  net-protocol
  open-uri
  open3
  openssl
  optparse
  pathname
  pp
  prettyprint
  psych
  resolv
  ruby2_keywords
  securerandom
  set
  shellwords
  singleton
  stringio
  strscan
  syntax_suggest
  tempfile
  time
  timeout
  tmpdir
  un
  uri
  weakref
  yaml
  zlib
)
_default_tool_gems=(
  bundler
  erb
  rubygems
)
_default_tool_gems_bins=(
  bundle
  bundler
  erb
  gem
)

prepare() {
  cd "ruby-${pkgver}"

  autoreconf -fiv
}

build() {
  cd "ruby-${pkgver}"

  # this uses malloc_usable_size, which is incompatible with fortification level 3
  export CFLAGS="${CFLAGS/_FORTIFY_SOURCE=3/_FORTIFY_SOURCE=2}"
  export CXXFLAGS="${CXXFLAGS/_FORTIFY_SOURCE=3/_FORTIFY_SOURCE=2}"

  ./configure \
    --prefix=/usr \
    --sysconfdir=/etc \
    --localstatedir=/var \
    --sharedstatedir=/var/lib \
    --libexecdir=/usr/lib/ruby \
    --enable-shared \
    --disable-rpath \
    --with-dbm-type=gdbm_compat

  make
  make rdoc capi
}

check() {
  cd "ruby-${pkgver}"

  # this uses malloc_usable_size, which is incompatible with fortification level 3
  export CFLAGS="${CFLAGS/_FORTIFY_SOURCE=3/_FORTIFY_SOURCE=2}"
  export CXXFLAGS="${CXXFLAGS/_FORTIFY_SOURCE=3/_FORTIFY_SOURCE=2}"

  #make check
  #make test-all TESTS="--exclude=test_checkout_submodules"
}

package_ruby4() {
  depends=(
    libgcc
    gdbm
    glibc
    gmp
    libffi
    libxcrypt
    libyaml
    openssl
    readline
    zlib
  )
  optdepends=(
    'tk: for Ruby/TK'
    'ruby4-docs: Documentation for Ruby'
    'ruby4-default-gems: Default gems which are part of Ruby StdLib'
    'ruby4-bundled-gems: Bundled gems which are part of Ruby StdLib'
    'ruby4-stdlib: Full Ruby StdLib including default gems, bundled gems and tools'
  )
  provides=(
    "ruby=${pkgver}"
    libruby.so
  )
  replaces=(
    ruby-cgi
    ruby-date
    ruby-delegate
    ruby-did_you_mean
    ruby-digest
    ruby-english
    ruby-etc
    ruby-fcntl
    ruby-fileutils
    ruby-find
    ruby-forwardable
    ruby-io-console
    ruby-io-nonblock
    ruby-io-wait
    ruby-ipaddr
    ruby-json
    ruby-net-http
    ruby-open-uri
    ruby-psych
    ruby-ruby2_keywords
    ruby-set
    ruby-stringio
    ruby-time
    ruby-tmpdir
    ruby-uri
  )
  conflicts=(ruby "${replaces[@]}")
  provides+=("${_default_gems[@]/#/ruby-}")

  cd "ruby-${pkgver}"

  make DESTDIR="${pkgdir}" install-nodoc

  install --verbose -D --mode=0644 BSDL COPYING --target-directory "${pkgdir}/usr/share/licenses/${pkgname}"
  install --verbose -D --mode=0644 *.md --target-directory "${pkgdir}/usr/share/doc/${pkgname}"

  # remove unrepreducible files
  rm --recursive --verbose --force \
    "${pkgdir}/usr/lib/ruby/gems/${_rubyver}/cache"

  # bootstrap switch
  if (( _bootstrap )); then
    # provide everything for a bootstrap build
    # use a reference to provides to srcinfo generation isn't confused
    declare -n bootstrap_provides=provides
    bootstrap_provides+=("${_default_tool_gems[@]/#/ruby-}" rubygems)
    bootstrap_provides+=("${_bundled_gems[@]/#/ruby-}")
    declare -n bootstrap_conflicts=conflicts
    bootstrap_conflicts+=("${_default_tool_gems[@]/#/ruby-}" rubygems)
    bootstrap_conflicts+=("${_bundled_gems[@]/#/ruby-}")
  else
    # remove de-vendored parts
    _remove_default_tool_gems
    _remove_bundled_gems
    # add standard dependencies
    depends+=(
      rubygems
    )
  fi
}

# remove bundled gems - they are provided as dedicated packages
_remove_bundled_gems() {
  local gem bin
  for gem in "${_bundled_gems[@]}"; do
    msg2 "removing bundled gem ${gem}"
    rm --recursive --verbose --force \
      "${pkgdir}/usr/lib/ruby/gems/${_rubyver}/gems/${gem}"-* \
      "${pkgdir}/usr/lib/ruby/gems/${_rubyver}/specifications/${gem}"-*.gemspec
    rm --recursive --verbose --force \
      "${pkgdir}/usr/lib/ruby/gems/${_rubyver}/extensions"/*-linux/"${_rubyver}/${gem}"-*
  done
  for bin in "${_bundled_gems_bins[@]}"; do
    rm --recursive --verbose --force "${pkgdir}/usr/bin/${bin}"
    rm --recursive --verbose --force "${pkgdir}/usr/bin/${bin}.lock"
    rm --recursive --verbose --force "${pkgdir}/usr/share/man/man1/${bin}.1"
  done

}

# remove default tool gems - they are provided as dedicated packages
_remove_default_tool_gems() {
  local gem bin
  for gem in "${_default_tool_gems[@]}"; do
    msg2 "removing default gem ${gem}"
    rm --recursive --verbose --force \
      "${pkgdir}/usr/lib/ruby/${_rubyver}/${gem}"*
    if [[ ${gem} != rubygems ]]; then
      rm --recursive --verbose --force \
        "${pkgdir}/usr/lib/ruby/gems/${_rubyver}/gems/${gem}"-* \
        "${pkgdir}/usr/lib/ruby/gems/${_rubyver}/specifications/default/${gem}"-*.gemspec
    fi
    rm --recursive --verbose --force \
      "${pkgdir}/usr/lib/ruby/${_rubyver}"/*-linux/"${gem}"
  done
  for bin in "${_default_tool_gems_bins[@]}"; do
    rm --recursive --verbose --force "${pkgdir}/usr/bin/${bin}"
    rm --recursive --verbose --force "${pkgdir}/usr/bin/${bin}.lock"
    rm --recursive --verbose --force "${pkgdir}/usr/share/man/man1/${bin}.1"
  done
}

package_ruby4-docs() {
  pkgdesc='Documentation files for Ruby'
  provides=("ruby-docs=${pkgver}")
  conflicts=(ruby-docs)

  cd "ruby-${pkgver}"
  make DESTDIR="${pkgdir}" install-doc install-capi
  install --verbose -D --mode=0644 BSDL COPYING --target-directory "${pkgdir}/usr/share/licenses/${pkgname}"
}

package_ruby4-bundled-gems() {
  pkgdesc='Bundled gems which are part of Ruby StdLib'
  provides=("ruby-bundled-gems=${pkgver}")
  replaces=(ruby-bundledgems)
  conflicts=(ruby-bundled-gems ruby-bundledgems)
  depends=("${_bundled_gems[@]/#/ruby-}")

  cd "ruby-${pkgver}"
  install --verbose -D --mode=0644 BSDL COPYING --target-directory "${pkgdir}/usr/share/licenses/${pkgname}"
}

package_ruby4-default-gems() {
  pkgdesc='Default gems which are part of Ruby StdLib'
  provides=("ruby-default-gems=${pkgver}")
  conflicts=(ruby-default-gems)
  depends=("${_default_tool_gems[@]/#/ruby-}")

  cd "ruby-${pkgver}"
  install --verbose -D --mode=0644 BSDL COPYING --target-directory "${pkgdir}/usr/share/licenses/${pkgname}"
}

package_ruby4-stdlib() {
  pkgdesc='Full Ruby StdLib including default gems, bundled gems and tools'
  provides=("ruby-stdlib=${pkgver}")
  conflicts=(ruby-stdlib)
  depends=(ruby4-default-gems ruby4-bundled-gems)

  cd "ruby-${pkgver}"
  install --verbose -D --mode=0644 BSDL COPYING --target-directory "${pkgdir}/usr/share/licenses/${pkgname}"
}

# vim: tabstop=2 shiftwidth=2 expandtab:
