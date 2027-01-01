# Maintainer: Paul Stemmet <aur@luxolus.com>

pkgbase='ceph-bin'
pkgname=('ceph-bin' 'ceph-libs-bin')
pkgver=20.2.5
pkgrel=3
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
sha512sums=('7a6a0852798ad4951b8ce5841b76bec8e48fa333a4965b0c5572327186be070d11ea9688be074366abf19badf50e194219d2ebd59ddfe8a0a3ec0052fafbd997'
            '56871a09a60591743ce7195004a64aa76d1003874c7e91c3760f5bdc4d03f0436ee5d8b11a7030132a14c9b312c63ff56d03715da62ed59c5ee787e863de85c6'
            'd9f092aa81b2effd67ce5ca36c160ee9dc58d125f1b912852de1326de57049ed0f065304727956e6ce8f1708d5b747fac52281604a7055e2231b97d722424370'
            '88935581d8fc37ddd8caec014cbe2c358016e64e6a33924f7140213552823d14561ce0b83d888e283b32190b0713681c53625def492a98b12d9b05cb77e9dd9e'
            'bf811a0c4d4300f5e68a3fd708039c3e486b14d5dc04357b56aab7e5b27ad09a9842a6e96bb4e86c006f67146b1eed1de87dc2eceb1cff0874ace8969ddb9d1f'
            'b7618249a8778bb8b232dd64713adfa260bab19e35e07a524261591b6ea667bd575a13010bb5f88f82e8ecc4f31a28ed4093f4520a8f6fb4723c31259504b1b1'
            '7e015ad1def8e4db4c6644e1f67b6a6f18efe5e372dc15486a7a6833dec4ea6429b10ed5045bee1d7a86608c49ae1ad2a924548cc8da46d76113f1b8366e1761'
            '800fa2f54a1699239cf07f464bc0234c37a3fe2fb916d6375006b3935cd0e76ba23629920a3bb57cc542112ffaa0c16dbb21350b3c0eac9bf4390b95fe691051'
            'ce4db9b9ce1af7e57adf6fea292f105d06cedc751538e0bb288858dbdf4a22000fdcd5a9c6ebeee15362acae4ffe59694674c8981b765365a080e83e1087cc5e'
            'e7d3226c8b0a2b5c28eda171aca889a74e2bdeaefc1006084b2649be9d26f98bd28c5ca31cf4315ef65ec7208a02075260a1e286ac5e19ebbabbf95cd4e192a0'
            '81cd196d7e861fbb9463c6b180b11651465f205216fac3701aaa5b1e2fdbe3e583e4f0813525a4d6b7e1c3d999a4ca10b600bde468de508e9af936c80a9fba4f'
            '6791c60099d634a8ccbbf6265dd67bf14ce670c67a27ff753de48848419c7c8650ca5d7c4304e9410584e656714d40eacc42ef3f47b245ce7a0376c954575261'
            '6289d57e669d387975e51d8c83b35dadbe9fb2b0c585155234e0e2d48076a287ac191f174b0c92f28d424360803beceb13a1ce52d9b32e1857c5f5e148f8b874'
            '26c96f384c6a5ad24dd7481485b72c353ac8184e4ea03f46bc042815ed63879796d516cbf568dea1085fc6b1385b7a7ca86c6349e68ba820e2a3896080d510c1'
            'd6cb1546c5083c00c4cd164d8ff6c209cb1936b04af5539d5371981a5f742379a7f94d0c6c851f0a381dd8a3675b2aa85cc983613f4367b6cde729c27e5d2e44'
            'cf969faa92b1faa775e2d5ea461ad1267e0e1cd8485e9fbf08d1fc830673e957539fc6fe76251304bbd21bdb9e2d2794ead53ddbeac083f6a5e16d67eba96f49'
            'c39dbcf410370964f4f43e8a4cc26dcd1f6d8c9dbe5997cc12121d3a1a4000bc7c7da2d408c7ab4b21318eb4d2e7811078a685739425d84705e8b94f9064047a'
            '454228c3f701958a56362693292ea0793c03edc33aba3abc5832b85a169a0ebfbbbcb34ff9461b260b287e995e9af5fb17b71be8139b03b7a842a24f35e01506'
            '45a0bf6e586c49df3f0932fa591af180839a0518400780a2142dbd722344fed27d397df69d5e525bb980e54ed57857d72c4342b2a160be854522548d2b43feed'
            '452d370ac21ade3911c2793a527a12a0cacbbfa25b9995ea7bd0a6997314c3b134ee9e246abdd57e109e5d6dc96d079b16829dca96ca6f2914cc06866f93bf6a'
            '0ed47764794f39993eeff9b6240f806249096017d28c2a4a96adb5e92a2b5c98bbd76109a649a190ad3878767f03642e09388ee964e56b3d1279d2043ba44fe0'
            '1c773e881a41496bbbd4f6672c381d036bc6eeaa51d06b6b8acffa4e4dbc9ae6cad80a77d2f6e7c42b3205a413868ddfb318b73dbc2501e9b7e53f4150b8e924'
            'a7290a380572ba20d938028bcb83256b2d7fdb240733c3908e5c154a4f6f65be16bb6fac24356aaa8cd330e968b3a344986f1d5fba18709333cbab59f24bb77d'
            'c114ba4bea71c62232b5cc142d8b8d56bc5a0ac5e9d1d8c537a797847a2ca1fbd025dfa49739e80dc34c4d806387e918ea5c544f6cb030e2d9b25bd90a204d50'
            '4f27c266da98a4e3eb1b7f4611de9909cef4ec2be782ba182829188fe4bedadab5550e3fe7bdf6f42a3c73d68c058b3f0d5a34cf38ee31dc7e4283104d134d19'
            '7f67998f61de137c3c381a493171c8f284ae335474dd0a63c5f39f96997593b5026028e480fcceb7ddc01c1b4fb420a21cba9488ef165c4294e49b6e540a0a75'
            'd8556b70dfc6a2f041ecb25689c31acff949810eab9d407251166ad9155b2208d26eaac11bb4bf94480067e252f594fa287ee32189b588e7dddaac7c4e59722a'
            '2787cfa7864fd46b57cc0c3ac7de7d4fe50e834be96c53641ca47ab1b69c7119415c92f1fbe489eb5822d5ff2675d709875548e9675258ceb145c469cd764f72'
            'de0002989e9b3a3509326587af41123df7fbb76aed3540cf6d655e98b9050ce7edd5013bc412c048e22985aeba8226411108b71bb89eeed4f03c8bd18a04bf21'
            'bd4f6338d9dc1e180a137da5e1481facfb9cdf7a17b1de4c8223d625e4176a379c84d6c4903c4959d0aec25ed0603b440bfdfcbd5ccbe2e038ebf981e1d0b372')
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
