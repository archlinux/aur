# Maintainer:  Chris Severance aur.severach aATt spamgourmet dott com
# Contributor: Keshav Amburay <(the ddoott ridikulus ddoott rat) (aatt) (gemmaeiil) (ddoott) (ccoomm)>
# Contributor: David Runge <dvzrv@archlinux.org>
# Contributor: Bruno Pagani <archange@archlinux.org>
# Contributor: Mirco Tischler <mt-ml at gmx dot de>

set -u
pkgname=pesign
pkgver=117.r0.gb279940
pkgrel=1
pkgdesc="Linux tools for signed PE-COFF binaries"
arch=(x86_64)
url="https://github.com/rhboot/pesign"
license=(
  GPL-2.0-only
  GPL-3.0-only
)
depends=(
  bash
  efivar
  glibc
  libgcc
  nspr
  nss
  popt
  util-linux-libs
)
makedepends=(mandoc)
options=(debug)
source=(
  $pkgname-$pkgver.tar.gz::https://github.com/rhboot/$pkgname/archive/$pkgver.tar.gz
  $pkgname-116-remove_root_check.patch
  $pkgname.sysusers
  $pkgname.tmpfiles
  $pkgname.service
  $pkgname-create-db.service
)
md5sums=('b14af796b200566caeed16cd45b6a788'
         '5eaf89220dbe9c44235c1410cdd21408'
         '22cb16b8ad6509c8625eaef613ecd616'
         'b1922bd2262384374c4aa9262005abcb'
         'fa384b4a114ed22c4f15678b296f21ac'
         'a2c1342392f98dc0dff5864129689171')
b2sums=('548ea04957d663c3cf5cc28c88f694ce8f221b407c65db6388e9d36184ff3f25f3860ae32470febad5075fb60417e750ecc3464b1a9165bc1d89e4317030b9e6'
        '3db9069b0a8173b7a186ded334beccfddaf8d19a03923671fc6a004a8f32cafeb3394e9db5ba543827fe14d6a4d10e4741d7572f486c821b003da2d1a0e11577'
        'c4a1934f747207ffc6414db831ef138318a062e3b7186891e5294b7fb87b843204070573c762aa8da519f9c076601d8d343fcd2c336c9f7f78ee32781e930def'
        'ea7e579848648df60da248f657402cdbe3b0b866e6dcf7c062a39914e297f1dde91ec8a7d7dcfa3081c4309604c464a9e3f1263795cc3001fdbaef711028d3e5'
        '8daa7a7b5042a1d19ef53092b4c200d5ce12736d72dd561fac1adf6262db18dfc54eeaad7cf28365e06dc8322ba435674d608fdeb165c86c9f148852c2e48cea'
        '94bb44d1a95a31958b2808ae70782c3f3e38c26a132659ded7cf7ba5548e39b790bf54e6e62f0b3634fbcd21d68b62108e2ce18b0689500982225f45ca5a3b2e')

pkgname+='-git'
options=('!strip' '!emptydirs' 'docs' '!debug')
_srcdir="${source[0]}"
_ar='https://gitlab.archlinux.org/archlinux/packaging/packages/pesign/-/raw/main/'
source=("${source[@]/#/${_ar}}")
source[0]="${_srcdir}"
_pkgver="${pkgver%%.r*}"
_srcdir="${pkgname}-${_pkgver}"
if [[ "${pkgname}" = *'-git' ]]; then
  pkgdesc+=' - GIT Version'
  conflicts=("${pkgname%-git}")
  provides=("${pkgname%-git}=${pkgver%.r*}")
  makedepends+=('git')
  _srcdir="${pkgname%-git}"
  source[0]="git+${url}.git"
  md5sums[0]='SKIP'
  b2sums[0]='SKIP'
pkgver() {
  local -
  set -u
  cd "${_srcdir}"
  git describe --long --abbrev=7 | sed -e 's/\([^-]*-g\)/r\1/' -e 's/-/./g'
}
elif [ "${pkgver}" != "${_pkgver}" ]; then
  source[0]="${source[0]//${pkgver}/${_pkgver}}"
pkgver() {
  local -
  set -u
  printf '%s' "${_pkgver}"
}
fi

prepare() {
  local -
  set -u
  cd "${_srcdir}"
  #git clean -x -d -f
  # -Werror, not even once
  sed -e 's/\-Werror//g' -i 'Make.defaults'
  local _f
  for _f in "${source[@]}"; do
    _f="${_f%%::*}"
    _f="${_f##*/}"
    if [[ "${_f}" = *.patch ]]; then
      set +u; msg "Patch ${_f}"; set -u
      patch -Nup1 -i "${srcdir}/${_f}"
    fi
  done
}

build() {
  make -C "${_srcdir}"
}

package() {
  local -
  set -u
  local pkgname="${pkgname%-git}"
  local make_options=(
    DESTDIR="$pkgdir"
    rundir=/run/
    libdir=/usr/lib/
    libexecdir=/usr/lib/
    install
    -C "${_srcdir}"
  )

  make "${make_options[@]}"

  # remove a lot of stuff that we don't need
  # rm -rfv "$pkgdir/"{run,var,etc/{rpm,pesign,pki},usr/lib}
  rm -frv "$pkgdir/"{run,etc/{rpm,pki/pesign-rh-test/}}

  install -vDm 644 $pkgname.sysusers "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"
  install -vDm 644 $pkgname.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"

  # install custom service, that can run as separate user
  install -vDm 644 $pkgname*.service -t "$pkgdir/usr/lib/systemd/system/"
  install -vdm 755 "$pkgdir/etc/pki/pesign"
}
set +u
