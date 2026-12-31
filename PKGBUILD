# Maintainer: Adityarup Laha <me@adityaruplaha.me>
# Maintainer: Adam Schadler <ajschadler at gmail dot com>
# Contributor: Iyán Méndez Veiga <me (at) iyanmv (dot) com>

pkgname=cmdstan
pkgver=2.40.0
pkgrel=2
pkgdesc="Command line interface to Stan, a platform for statistical modeling and high-performance statistical computation"
arch=(x86_64)
url="https://mc-stan.org/"
license=('BSD-3-Clause AND Apache-2.0 AND BSL-1.0 AND MIT AND MPL-2.0')
depends=(
  gcc
  glibc
  libgcc
  libstdc++
  make
)
# users link their models against the static libraries and objects built here
options=(!lto)
source=(
  "https://github.com/stan-dev/$pkgname/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz"
  cmdstan.sh
)
b2sums=('1d1245ee4c642f24836b73404d7e0b3d4c3df6c76ddedbc5799cf595e3eb089f3bb78ac8720457b5fada2629a837b825c24821f5f862cfe030effda40fb153d0'
        '24dc0782ebcb33b221ee5b73e7f05e2465d7ff2d92f7a9cccc0681938b5d676aca86451e4e7df48c62c94b58004384e168678f16e933a350de281d521e231d76')

prepare() {
  cd "$pkgname-$pkgver"
  # A precompiled header is tied to the exact gcc version, and users cannot
  # rebuild it in /opt after a gcc update.
  echo 'PRECOMPILED_HEADERS=false' > make/local
}

build() {
  cd "$pkgname-$pkgver"
  local tbb=stan/lib/stan_math/lib/tbb
  local ldflags_tbb="-Wl,-L,$PWD/$tbb -Wl,-rpath,/opt/$pkgname/$tbb"
  make LDFLAGS_TBB="$ldflags_tbb" build
  # for models compiled with STAN_THREADS
  make STAN_THREADS=true src/cmdstan/main_threads.{d,o}
}

check() {
  # Compile and run a model the way a user does, with the installation read-only.
  local cmdstan="$srcdir/$pkgname-$pkgver" flag
  chmod -R a-w "$cmdstan"
  for flag in '' STAN_THREADS=true; do
    rm -rf model
    mkdir model
    cp "$cmdstan"/examples/bernoulli/bernoulli.{stan,data.json} model
    make -C "$cmdstan" $flag "$srcdir/model/bernoulli"
    (
      cd model
      ./bernoulli sample data file=bernoulli.data.json output file=output.csv
      LD_LIBRARY_PATH="$cmdstan/stan/lib/stan_math/lib/tbb" "$cmdstan/bin/stansummary" output.csv
    )
  done
  chmod -R u+w "$cmdstan"
}

package() {
  install -d "$pkgdir/opt" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership "$pkgname-$pkgver" "$pkgdir/opt/$pkgname"
  # The .o files stay: make rebuilds them in /opt if they are missing.
  rm "$pkgdir/opt/$pkgname"/bin/{linux,mac,windows}-stanc

  ln -s "/opt/$pkgname/bin/stanc" "$pkgdir/usr/bin/stanc"
  ln -s "/opt/$pkgname/bin/stansummary" "$pkgdir/usr/bin/stansummary"
  ln -s "/opt/$pkgname/bin/diagnose" "$pkgdir/usr/bin/stan-diagnose"
  ln -s "/opt/$pkgname/bin/print" "$pkgdir/usr/bin/stan-print"

  install -Dm644 cmdstan.sh -t "$pkgdir/etc/profile.d"
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
