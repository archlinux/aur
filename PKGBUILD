# Maintainer: Hector Martinez-Seara Monne <hseara ##[at]## gmail?com>

pkgname=plumed
pkgver=2.10.2
pkgrel=1
pkgdesc='An open-source plugin for enhanced sampling, free energy calculations and trajectory analysis in molecular systems.'
url='https://www.plumed.org/'
license=('LGPL-3.0-only')
arch=('x86_64')

depends=('gcc-libs' 'lapack' 'zlib' 'gsl' 'netcdf' 'patch')
optdepends=('vmd-molfile-plugins: Support for additional trajectory formats')

source=("https://github.com/plumed/plumed2/releases/download/v${pkgver}/plumed-${pkgver}.tgz")
sha256sums=('21f82c904c5f997a065d150cb750d93b8c3584822cb9c5b34ba64854629fa29f')

build() {
  cd "$srcdir/$pkgname-$pkgver"

  # Extend trajectory format support if VMD plugins are installed.
  if [[ -d /usr/lib/vmd-molfile-plugins ]]; then
    msg2 "Adding VMD molfile plugin support"
    export LDFLAGS+=" -L/usr/lib/vmd-molfile-plugins -lnetcdf"
    export CPPFLAGS+=" -I/usr/include/vmd-molfile-plugins"
  fi

  ./configure --prefix=/usr --disable-mpi
  make
}

check() {
  cd "$srcdir/$pkgname-$pkgver"
  make regtest
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install

  # Configure the PLUMED runtime kernel.
  install -Dm644 /dev/stdin "$pkgdir/etc/profile.d/plumed.sh" <<'EOF'
export PLUMED_KERNEL="${PLUMED_KERNEL:-/usr/lib/libplumedKernel.so}"
EOF

  install -Dm644 /dev/stdin "$pkgdir/etc/profile.d/plumed.csh" <<'EOF'
if ( ! $?PLUMED_KERNEL ) then
  setenv PLUMED_KERNEL /usr/lib/libplumedKernel.so
endif
EOF
}
