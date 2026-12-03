# Maintainer: Joe Pizzimenti <joe.pizzimenti2@gmail.com>

pkgname=openmodelica-bin
_omver=1.27.2
_debver=1
pkgver=${_omver}
pkgrel=1
pkgdesc="A complete Modelica modeling and simulation environment (from pre-built .deb binaries)"
arch=('x86_64')
url="https://openmodelica.org/"
license=('OSMC-PL')
provides=('openmodelica' 'openmodelica-omc')
conflicts=('openmodelica' 'openmodelica-omc' 'openmodelica-git')

depends=('bash' 'blas' 'boost' 'clang' 'cmake' 'curl' 'expat' 'glibc' 'gcc-libs' 'hwloc' 'icu' 'lapack' 'libcurl-gnutls' 'libglvnd' 'mesa' 'ncurses' 'omniorb' 'openmp' 'openscenegraph' 'python' 'python-numpy' 'python-pyzmq' 'python-simplejson' 'python-svgwrite'  'qt6-5compat' 'qt6-base' 'qt6-declarative' 'qt6-positioning' 'qt6-svg' 'qt6-webchannel' 'qt6-webengine' 'readline' 'sundials' 'suitesparse' 'tracexec' 'util-linux-libs')

optdepends=(
    'java-runtime: For Java CORBA interface'
    'python-ompython: For OpenModelica-Python Integration'
    'python-statsmodels: For running test/doc scripts'
    'python-junit-xml: For running test/doc scripts'
    'python-natsort: For running test/doc scripts'
    'ruby: For running test/doc scripts'
    'texlive-bin: For LaTeX documentation generation in OMNotebook'
    'texlive-latex: For LaTeX documentation generation in OMNotebook'
)

_baseurl="https://build.openmodelica.org/omc/builds/linux/releases/${_omver}/pool/contrib-resolute"

source=(
    "${_baseurl}/drcontrol_${_omver}-${_debver}_all.deb"
    "${_baseurl}/drmodelica_${_omver}-${_debver}_all.deb"
    "${_baseurl}/libomc_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/libomccpp_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/libomcsimulation_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/libomplot_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/libomsensplugin_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/libomsimulator_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/omc-common_${_omver}-${_debver}_all.deb"
    "${_baseurl}/omc_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/omedit_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/omlibrary_${_omver}-${_debver}_all.deb"
    "${_baseurl}/omnotebook_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/omplot_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/omshell-terminal_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/omshell_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/omsimulator_${_omver}-${_debver}_amd64.deb"
    "${_baseurl}/openmodelica_${_omver}-${_debver}_amd64.deb"
)

noextract=("${source[@]##*/}")

sha256sums=('03458a6442856f657bcb22f8aa0ffa5ca1528341ff7897fb46ae833aead44a56'
            '43476bfc185efb4ebd472456fff47367733ce57ddc05a9d21a87bead1fb977b3'
            'a94fd99e105975a6174d61b18d20bc7c4cae6797f4acf49ef9f6f62266eef2dd'
            '64d56815aa32f4bc7475d5b2ade98e6d077f47e54890baa8fda99394e92cb582'
            '1acb6ab8cf3c4e9f0b0c8b45ad789859fe5666ec373f4fb4fb09688e000ad274'
            'b0bdde78006633c820a8970f74fc317f155038fd4ec8d5c356f0315942774d16'
            '7e391262c2a0384147da16e2cd5d46916d85daa2b08aaa804c5c6fa509c522b7'
            'e67b43532b1b246ebed728f4eaadfe6cf59d19c1d4dc8b218f5d9998e4899f5f'
            '86ba5d2c2c9bd0493f8fed45978afd4482176eaf616e26c29e40b7878346a22c'
            'ac0660ee450191df5a465ebe926353ea3d52407d916312236fdd3f74fc794856'
            '8230e7cb97e5300bf56b81244ce3c0ce5b2bee2ca3bfed0ce5554c9741ff34cc'
            '61952b89f834de02a58bc8d619b3473682f1f6d3f504abdc90972561231dc07f'
            '11606be503a15ef075bd578053d84d9cc3f74d7062ce2b454881d2690d769d34'
            '4021c6bec3319813efb35f8c0c92ae4f43bea52f31e70b424181012fc415e9b6'
            '921fe888752869a485071eff7d5fb67e338720508136d5bda3bd0e4f2af2c119'
            '60debc7f7623f31f315d388175f1db5cd9fde4e9ca3bdcd8c3a214eb4fcf6922'
            '575ff35c70e011fc4d474bc9d68129dae6d6a1aa84a2b8a43677c278fbc9342e'
            '0bd214268a97efeee49f1846d9fd56882e7afab9c36b61310c07acaf51ee4221')

package() {
    for deb in "${source[@]}"; do
        msg2 "Extracting $(basename "$deb")..."
        ar p "$srcdir/$(basename "$deb")" data.tar.zst | tar -x --zstd -C "$pkgdir/" --no-same-owner
    done

    install -d "$pkgdir/usr/share/applications"

    mv "$pkgdir/usr/share/applications/"{omedit,openmodelica-omedit}.desktop
    mv "$pkgdir/usr/share/applications/"{omnotebook,openmodelica-omnotebook}.desktop
    mv "$pkgdir/usr/share/applications/"{omshell,openmodelica-omshell}.desktop

    install -Dm644 "$pkgdir/usr/share/doc/openmodelica/copyright" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Previously had these here to remove broken symlinks, no longer needed.
    # rm "$pkgdir/usr/include/omc/cpp/boost"
    # rm "$pkgdir/usr/include/omc/omsicpp/boost"
}
