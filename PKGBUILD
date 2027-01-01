# Maintainer: Paul Stemmet <aur@luxolus.com>

pkgbase='ceph-bin'
pkgname=('ceph-bin' 'ceph-libs-bin')
pkgver=20.2.5
pkgrel=2
pkgdesc='Distributed, fault-tolerant storage platform delivering object, block, and file system'
arch=('x86_64')
url='https://ceph.com/'
license=('GPL-2.0-or-later OR LGPL-2.1-or-later OR LGPL-3.0-or-later')
options=('emptydirs')
_artifact=v${pkgver}-${pkgrel}
_ceph_libs_packages=(
  ceph_{common,compressor,crypto,erasure}
  lib{rados,cephfs,rbd,rgw,cephsqlite}
  python_{ceph_common,rados,rbd,cephfs,rgw}
)
_ceph_packages=(
  ceph_{tools,test,volume}
  ceph_{rados,base,mon,mgr,osd,mds,rbd,cephfs,rgw,node_{proxy,exporter}}
  cephfs_{top,shell}
)
source=(
  $(
    printf '%s\n' "${_ceph_libs_packages[@]}" "${_ceph_packages[@]}" \
    | xargs -I@ printf '%s::%s ' \
      "@_${pkgver}_${pkgrel}.tar.zst" \
      "https://github.com/bazaah/aur-ceph/releases/download/${_artifact}/@_linux_${arch}.tar.zstd" \
  )
)
sha512sums=('572d5ecd45351f47a73d525dfa27d1a1840e96d1ff7c54323b2f7d363dce2447fffaa499817b7c2942bf278614c820afb8df79a013387c176c2c213d08319522'
            '9d456db6512b0e5e6cf7bb957e8b118822bb32637d19183e3f5635e78df76e0f8b11092fbf660bee0eb2bde59c408e9ec6063c9b3541b2dc0078e071f2068e6c'
            '0d6b2b5c9b9ef1c90792b16457aa9cf749ff87756ba34a1a828d6b579b7f8110cebd8764cd927a98fffd66caac21ddf33c77a254945841703d9c237bc30c36c8'
            'e65eceebb2d0eb7449bfa579b463979338927e4bcdae719a49830c2c5120f1d4555d33bafa53aaca8fb1d521ff3b71eeb59f0d6694ad29a5a7246549cf3752a8'
            '7f22ac5a4c7e557362f0d2b56732f864e614d25232299095ea62f02ee3f1fee34c76f28b86d60d465f9d85ac05fbd403a29751293597d52c94ec14b05d9ecc1c'
            '29ac9147bebbb8d446d9fb33591455613556cd7d1b23176b837f252e9c7f486d67c2f19d533bf75adb83d597bac585593106b1998f3e11f416dabfbf24658835'
            'ed45e3ee21fe1ba3be593a05a73ac2a558e8b1970133c2b398adc3fcca58d5b156c8d7d4c4a903a56acd4e531c6a5bff3da4873ead465014b2ad8fc873fb208b'
            '09f1efc757b77e934dfc3ed2d7542397b8c19256dc5274dcbf53931b46e0267de955b0552152948f91cf90159cf2060b17aed8e32216d07ad8d4d33d41a0bb97'
            '52ba9fa0c81a176d3c96702e81e086b41445b05334d1e9d030459485a4167ab1a7c5fea173af792361793990d14950fb254b496fd57876ae3a65aa2155d491a2'
            'eb62735db535198e89385602e1c4e8c9dbe15e57d011cefa99766821c69288f99c14d49d1c2142423fa00237c9b679954d56c4adac4ac87d3ab6ce855dcea21e'
            '55bbcef219a651fab09058067212640de8d2d5d28d1583807342de6a78021d87f604d8984fec3cf5229dcb8dd79ef3c5cd32dd557b11faaf1da1e803e8d532fa'
            '4e49b4965c0e93ce33899f12e465bd1531c97b38bdb54d552853399b8fe87e54584bb7691eb4ba12cedf1970f19be5774d9c9b6d2feb294aab4f1e8febb5b94a'
            '47cbd8bc8094255dffdb9ec944535ca4a6ffba3cb8ffcb515270617437ff7e353acefc5f52e0b65bdd06d9ce04105bc809c5973c587403424d09a71a13d3a061'
            '3d3ea547347e58517839a0380ab377687d37f6d3147fd40740fb9e55626402fa8cd33637d3f66ebc032442e32d2aa1accb76caba61d2b2695ac365672aa6aa00'
            '718a43528973f70039f14b92775a8b99e680011dca200b56e6cc32efb694b61d8423016a0fecf05eaa83e52d117213b377038dc0f448f5da660e9b966fdc1eb5'
            'b12c867bf7425d9635dd279c758e3f78b46b47b0bc2af922430c39c950e978b0d60615a156937050078d39b5c19b7837f3c801e061fcbcae5ac141d6859dc5e1'
            '26674cbd2f3fb7c615d0ca10e93784c41d564b486e4f6b8555201e5b146c1000092508137f45d15659d1c7e6fceaacf5c8d0cc3329b9115f123ec8519e55e83d'
            'cdad8e275f5d68997445d82331d705f3bfc9a6244ff49f15919ccc1251c91a374e8ae5f3f68701bf3f01d1a2ee0325754a066eb849d7b52c5cebaa55a629b571'
            '95b74efc18db03a9ccea768bb1bd4ac1fb5a30e5083f6a821a384025c5756bef7916166e28a5f2a900910370f60b686820cf981f646f80ec7dd1ca26a0b0b1e7'
            '6b547b08223915aeb02702f766282f232ee69665178ce7a7406567e1a21471ba25036114584a537cef75ab91376b3971d2e4fbd253239c42c61e2da7f58ecbb7'
            '67444798341a98f037fc902f628fd122a046f9d497eb19fc7bc45dc55f537115ad021e504f602b2421e4f06e8e32f793d0ad9aafd4d5602ac84300aa9d73522b'
            '85a47a4bd760aa8d29f348b9aebee60e3e9f048217be44c339f5e596db998e682e994837f6991b25a77b68c352e861e814a430a388fd538b97e34dac66ad5dce'
            '3fe26a146d13ec295d8cc2825c650a3132d6ad56402254ac073b83ba9eebaf4fdcfaed3656d983dcde2b4cecbbe886691815ff79fb346f85f338a54d48bd1f75'
            '08cbd5a946dffd306ab75bc85a987e3b83fb28e72e216f5d8e91f3eb41002151faaaa7bb0d19529ef17635f24f1dc49abe6f087e5bbe71b039a873a92ebe71ac'
            'b84c2c52682b02b6351aa924385704e9c67fb1f748d33999c8210ac3cab420aa5f795f4d4e1f671ef9b18b26b050e2f6422507835ccd1a24110e3cdc964439e1'
            '3c0176e6cc7ddc1f462a3f109e2ca38366dc1b0a75efb2fc3050edb51d5a5ee8fd6c22b65d5dddc7adab2873a8aa12729a2465daf4ed8b5852ab16dd8849f784'
            'ba4520aaedf4c164e946ac9756e6c8c6d8ad6b7c66ed5b94ec54b444916263bc235cc7d29f284257e881e9d22c433f7caeadc73750e0d98b645a95a6a32bd9da'
            '74982ce6e66d2e435d3d8fd5010bc71f1f6c01535432f3876100369655d45e4821e8c5d2dbe2eb4c96dbe891491b4a69ae2be0bc168524bb3c6baf7dc84e3b51'
            '3d70e9408d7fc379b1a1d64c6cd044888121c826ac77899cc49c072f26face9e30ac635855c84f57e8650d027e7fa7dfca6b447e53752bd562fa411bbf035bc7'
            '55f769bba2dbed354f8825e9d9a8da6330b9460d591ce84dee40227a522bc7a1386a9208f0674bf92cc20c68a26a7cb42f362f833c130a48c18f2ff875c4ce8e')
# Don't extract source archives
noextract=("${source[@]%%::*}")

package_ceph-libs-bin() {
  depends=(
    'bash'         'boost-libs'     'cryptsetup'      'curl'        'expat'
    'fmt'          'glibc'          'gperftools'      'keyutils'    'libaio'
    'libatomic'    'libcap'         'libgcc'          'libnbd'      'librabbitmq-c'
    'librdkafka'   'libstdc++'      'libutil-linux'   'libxcrypt'   'lua53'
    'lz4'          'nss'            'oath-toolkit'    'openssl-3'   'python'
    'snappy'       'systemd-libs'   'zlib'            'zstd'

    'python-prettytable'  'python-setuptools'  'python-yaml'
  )
  provides=('ceph-libs')
  conflicts=('ceph-libs')

  cd "${srcdir}"

  local p ; for p in "${_ceph_libs_packages[@]}"; do
    tar \
      --exclude='.*' \
      --zstd \
      -x -f "${p}_${pkgver}_${pkgrel}.tar.zst" \
      -C "${pkgdir}"
  done
}

package_ceph-bin() {
  depends=(
    "ceph-libs-bin=${pkgver}-${pkgrel}"

    'bash'         'boost-libs'   'cryptsetup'   'expat'          'fmt'
    'fuse3'        'gawk'         'gperftools'   'libaio'         'libatomic'
    'libcap'       'libcap-ng'    'libgcc'       'libnl'          'librabbitmq-c'
    'librdkafka'   'libstdc++'    'lua'          'lvm2'           'oath-toolkit'
    'python'       'snappy'       'sqlite'       'systemd-libs'


    'python-bcrypt'      'python-cheroot'     'python-cherrypy'             'python-cmd2'                'python-colorama'
    'python-coverage'    'python-dateutil'    'python-importlib-metadata'   'python-jinja'               'python-jmespath'
    'python-jsonpatch'   'python-packaging'   'python-pecan'                'python-prettytable'         'python-pyopenssl'
    'python-requests'    'python-scipy'       'python-setuptools'           'python-typing_extensions'   'python-urllib3'
    'python-werkzeug'    'python-xmltodict'   'python-yaml'
  )
  optdepends=(
    'smartmontools: disk monitoring via S.M.A.R.T'
    'nvme-cli: disk monitoring for NVMe drives'
    'cephadm: Required if cluster is managed via cephadm'
    'python-kubernetes: For mgr/module:rook,k8sevents'
    'python-numpy: For mgr/module:diskprediction_local'
    'python-influxdb: For mgr/module:influx'
  )
  backup=(
    'etc/logrotate.d/ceph'
    'etc/udev/rules.d/50-ceph-rbd.rules'
    'etc/sysctl.d/90-ceph-osd.conf'
    'etc/sudoers.d/90-ceph'
  )
  conflicts=('ceph')

  cd "${srcdir}"

  local p ; for p in "${_ceph_packages[@]}"; do
    tar \
      --exclude='.*' \
      --zstd \
      -x -f "${p}_${pkgver}_${pkgrel}.tar.zst" \
      -C "${pkgdir}"
  done
}

# vim:set ts=2 sw=2 et:
