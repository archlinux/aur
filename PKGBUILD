# Maintainer: Adityarup Laha <me@adityaruplaha.me>
# Maintainer: Adam Schadler <ajschadler@gmail.com>

_pkgname=cmdstanr
_pkgver=1.0.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="R Interface to 'CmdStan'"
arch=(any)
url="https://mc-stan.org/cmdstanr/"
license=('BSD-3-Clause AND CC-BY-4.0')
depends=(
  cmdstan
  r-checkmate
  r-data.table
  r-jsonlite
  r-posterior
  r-processx
  r-r6
  r-rlang
  r-withr
)
optdepends=(
  r-bayesplot
  r-ggplot2
  r-knitr
  r-loo
  r-progressr
  r-qs2
  r-rcpp
  r-rcppparallel
  r-rmarkdown
  r-testthat
  r-vctrs
)
source=("$_pkgname-$_pkgver.tar.gz::https://github.com/stan-dev/$_pkgname/archive/refs/tags/v$_pkgver.tar.gz")
b2sums=('c089712c98338fa260234d7ce086c4eb19edaef18c1e6f1fd4b4b9229398e29959ef67cab42726e9905e5312e8aec850983a673d063157d611eb058c550e1051')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname-$_pkgver"
}

check() {
  # Find the packaged CmdStan, then compile and run its example model.
  CMDSTAN=/opt/cmdstan R_LIBS="$srcdir/build" Rscript --vanilla - <<'R'
library(cmdstanr)
example <- file.path(cmdstan_path(), "examples/bernoulli")
model <- cmdstan_model(file.path(example, "bernoulli.stan"), dir = tempdir(),
                       cpp_options = list(stan_threads = TRUE))
fit <- model$sample(file.path(example, "bernoulli.data.json"), chains = 2,
                    threads_per_chain = 1, seed = 1)
stopifnot(all(fit$return_codes() == 0))
print(fit$summary())
R
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"

  install -Dm644 "$_pkgname-$_pkgver/LICENSE.md" -t "$pkgdir/usr/share/licenses/$pkgname"
}
