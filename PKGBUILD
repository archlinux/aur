# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Gilwiljam <gillbilljam@gmail.com>
# Contributor: Aditya Sirish <aditya@saky.in>
# Contributor: Vladimir Tsanev <tsachev@gmail.com>
# Contributor: [Vitaliy Berdinskikh](mailto:ur6lad@archlinux.org.ua) aka UR6LAD

_pkgname=asm
pkgname=java-${_pkgname}
pkgver=9.11.1
pkgrel=1
pkgdesc="An all purpose Java bytecode manipulation and analysis framework"
arch=('any')
url="https://asm.ow2.io/"
license=('BSD-3-Clause')
depends=('java-runtime')

_repository="https://repository.ow2.org/nexus/content/repositories/releases/org/ow2/${_pkgname}"
_subpkgs=('.' 'all' 'analysis' 'commons' 'test' 'tree' 'util' 'xml')

source=()
noextract=()
for i in "${_subpkgs[@]}"; do
  case "$i" in
    all)
      _subver="5.2"
      ;;
    xml)
      _subver="6.2.1"
      ;;
    *)
      _subver="$pkgver"
      ;;
  esac

  if [[ "$i" == "." ]]; then
    _spname=""
  else
    _spname="-$i"
  fi

  _fname="${_pkgname}${_spname}-${_subver}.jar"
  source+=("${_repository}/${_pkgname}${_spname}/${_subver}/${_fname}")
  noextract+=("${_fname}")
done
source+=("LICENSE")

sha256sums=('ae4e6e10d59d0a1500317764b21881ad883f8550e33c66e6142f7032c6fb566c'
            '7fbffbc1db3422e2101689fd88df8384b15817b52b9b2b267b9f6d2511dc198d'
            '3a91769287d0a186333d6e384e5d4eec37e4b8f705dcf920ff4aea4cc452fac2'
            '6a5095ec53726156a78b2cd2efd45bc4e877754eca7c234f61224a53d6bfa661'
            '81e52c16e7c5fd7d92eb3b6ea9a390aeeb7782f9b3714f246bded2ea85f2b57e'
            '2b15c3c1b288a9fad3bb2cd6d988ba9521554914ed1f2a2029141fa3f483154a'
            '23fdffacdfc38f447cbd8b80e058f462451fa5d4709e437067d530fa6513579d'
            '361d2018f3262698c94837fcdea91059b2afeba11ecc109f618979561c36ebbf'
            '02f021ae8f8f2f205d36b20790eedd6a871dd3007ddf160c8692b6f3a3284fc7')

package() {
  mkdir -p ${pkgdir}/usr/share/{java/$_pkgname,licenses/$pkgname}

  cd "${srcdir}"

  install -m 644 LICENSE ${pkgdir}/usr/share/licenses/${pkgname}

  for i in *.jar; do
    install -m 644 ${i} ${pkgdir}/usr/share/java/${_pkgname}
    _newname=${i##*\/}
    _newname=${_newname%-*}.jar
    ln -sf ${i} ${pkgdir}/usr/share/java/${_pkgname}/${_newname}
  done
}

