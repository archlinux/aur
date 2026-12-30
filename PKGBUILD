# Maintainer: Hartmut Seichter <hartmut [at] gmail [dot] com>
# Contributors:
# - Julian Eckhardt <julian [at] eckhardt [dot] fi>
# - Paulo Marcos <contato-myghi63 [at] protonmail [dot] com>
# - Dominik Wetzel <dimonok [at] web [dot] de>
# - Arne v.Irmer < 	archlinux [at] a-vi [dot] de >
# - and others ...
#

pkgname=kyocera_universal
pkgver=10.1.20260709
pkgrel=4

major=$(cut -d '.' -f 1 <<< $pkgver)
minor=$(cut -d '.' -f 2 <<< $pkgver)
date=$(cut -d '.' -f 3 <<< $pkgver)

pkgdesc="Kyocera Printing Package for many Kyocera printers (stripped of kdialog${major})."
arch=('x86_64' 'i686')
url="https://www.kyocera.com/"
license=('other')

depends=('cups-filters'
    'libcups'
    'dbus'
    'libstdc++'
    'glibc'
    'krb5'
    'libgcrypt'
    'python-reportlab'
    'python-setuptools'
    'python-pypdf'
    'zlib')

makedepends=('unzip' 'wget')

# we have no debug symbols
options=('!debug')

provides=('kyocera-cups')
conflicts=('kyocera-cups')

_dl_package="KyoceraLinuxPackages-${date}.tar.gz"
source=("https://dam.kyoceradocumentsolutions.com/content/dam/gdam_dc/dc_global/executables/web/${_dl_package}")

sha256sums=('14235a8e4dbe9f2fdff481252e2cc64431f59a7dcf2497ef54852fb30211568f')

if [ "$arch" == "x86_64" ]; then
  _arch="amd64"
else
  _arch="i386"
fi

# use a build dir for Debian data package
_build_dir="_build"

###########################
# CHOOSE YOUR REGION HERE #
###########################
# Region="EU"
Region="Global"

prepare() {
    # extract Debian package
    cd ${srcdir}
    tar xfz ${_dl_package}
    ar xv Debian/${Region}/kyodialog_${_arch}/kyodialog_${major}.${minor}-0_${_arch}.deb
}

build() {
    # reset and extract into build directory
    rm -rf ${_build_dir}
    mkdir -p ${_build_dir}
    tar xzf data.tar.gz -C ${_build_dir}
}

package() {

    # only work from build directory
    cd ${srcdir}/${_build_dir}

    # convenience ...
    local _cups_filter_dir=usr/lib/cups/filter

    # create structure
    mkdir -p ${pkgdir}/usr/bin
    mkdir -p ${pkgdir}/usr/share/doc
    mkdir -p ${pkgdir}/${_cups_filter_dir}

    # use a fixed list in case things change again
    local _cups_filter=(
        'kyofilter_kpsl_X'
        'kyofilter_pdf_X'
        'kyofilter_pre_X'
        'kyofilter_ras_X'
        'kyofilter_X')

    # cups filter
    for _filter in "${_cups_filter[@]}"
    do
        install -m755 ${_cups_filter_dir}/${_filter} ${pkgdir}/${_cups_filter_dir}/${_filter}
    done

    # PPDs into a model folder ()
    local _ppd_dir=usr/share/kyocera${major}.${minor}/ppd${major}.${minor}

    # model based PPD directory (like gutenprint and foomatic)
    local _model_ppd_dir=${pkgdir}/usr/share/cups/model/kyocera
    mkdir -p ${_model_ppd_dir}

    # globbing for all PPDs
    for _ppd in ${_ppd_dir}/*.ppd
    do
        install -m644 ${_ppd} ${_model_ppd_dir}
    done

    # install copyright and 3rd party licenses
    install -D -m644 "usr/share/doc/kyodialog/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/COPYRIGHT"
    install -D -m644 "usr/share/doc/kyodialog/Third_Party_License.pdf" "${pkgdir}/usr/share/doc/${pkgname}/Third_Party_License.pdf"

    # finally install PPD writer
    install -m755 usr/bin/kyoPPDWrite_X ${pkgdir}/usr/bin/kyoPPDWrite_X
}
