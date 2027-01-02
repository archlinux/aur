# Maintainer: Josip Ponjavic <josipponjavic at gmail dot com>
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=noto-fonts-lite
epoch=1
pkgver=2027.01.01
pkgrel=1
pkgdesc='Google Noto TTF fonts (lite version)'
arch=(any)
url='https://fonts.google.com/noto'
license=(custom:SIL)
optdepends=('noto-fonts-cjk: CJK characters' 'noto-fonts-emoji: Emoji characters'
            'noto-fonts-extra: additional variants (condensed, semi-bold, extra-light)')
provides=(ttf-font noto-fonts)
conflicts=(noto-fonts)
_url="https://github.com/notofonts/notofonts.github.io/raw/noto-monthly-release-${pkgver}/fonts"
source=("${_url}/NotoSans/hinted/ttf/NotoSans-"{Black,BlackItalic,Bold,BoldItalic,Italic,Light,LightItalic,Medium,MediumItalic,Regular,Thin,ThinItalic}.ttf
        "${_url}/NotoSansMono/hinted/ttf/NotoSansMono-"{Black,Bold,Light,Medium,Regular,Thin}.ttf
        "${_url}/NotoSerif/hinted/ttf/NotoSerif-"{Black,BlackItalic,Bold,BoldItalic,Italic,Light,LightItalic,Medium,MediumItalic,Regular,Thin,ThinItalic}.ttf
        "noto-fonts-license::${_url}/LICENSE"
        66-noto-sans.conf 66-noto-serif.conf
        46-noto-sans.conf 46-noto-serif.conf)
sha256sums=('5d4d9e0ded710a4603e10afebfce2c2d56fa0d216890e8915511d2a53a004c1c'
            '828d361910e9e3f7e323b73cf6de65f9117a4eea5283f5a92a8b214029a593cc'
            '1df075a380fc7cb898acf64c1f7b3b4dd780de3caa860178bf929de35817a913'
            '1b602a9d6353be42c91df097a4857b69fa2696f26703d7a33b54a15d87c2622c'
            '467e3f89eeca4108bb8710a2b9e0cf2281ac56d5b0609211a83776d0505eecb5'
            '8bf10e8d399c5b70554eb76fe2629899a1098f1a8acb599804b76c619845ce0c'
            'd87516896610c58ad9fcc4c7a75d84e98917941975a74b932b894f0d7126be44'
            '635d93d1131d791f2576de90b3bb0f7cdf61929906e8420a61b5f7f8e76420bb'
            '2c103ff3735d1adffe0cc07f5121492a1ccbb271f46e54bb35d753445b5b3693'
            '478c558ea716033cd60c03438f628dfa75694dcf6b5f6d505a2f05fd2b4f3823'
            'ebcc5796482176cca93418db799297554fa9f739489e81fb707990d9300841cb'
            '7d61c442bb785d16a22f3acd436e953bef5b24021137bc0c2a14c560a074ab02'
            '54f1eb88c9aef51160bfb2678736c8fd50412857b9e4c609ca55ea3fc3012d33'
            '036922e0b16d008fec7ced395a26c8bc6b110cc15cdb8b7757c433ff1864959b'
            'a59d0c2e91d6a76ca5f0772e15942b6229b502be12a99b36cfe09b924c1466f8'
            'e1fd829ca27e10eb2a9ba9f096bae1b0d0cb8fb963815c5ae3957c79f708acc9'
            'db4d43374dcaf3d613296f6305c98b6c6a6a479fafa0c59fc4b5f3d3fafbf7d0'
            '2fb0cba710ee75ace026351e543ea1f2f3002b635391cef20810763d559d43f6'
            'fe00a6442f96ca0ab8de868ed837a26810a984f1389298430133d22c91790230'
            '443e4b1f493cd67c97ddaba43d4e5c77871ab762bdc28a054328992d86cd3de3'
            '96656aa5cec8f1d6fd0e804c1fad397e1a1cfa082e6642124e0bda68cd8363ce'
            'c710c5b9cf354ae46e7a10472a08019b28220fafeb5887a482a76856f8f6fc0b'
            '749e80e313ef711f9373c6cce17c72297ef05490b3dcda7967d1d5d90bf1183f'
            '0f3960036f3f9c3c88f813ac9c51681645c21df60aadaf4a34a4767a2e8aadbd'
            '320bf4124bb3f702602265aa543ceada4e9de54b4dfd00e84382c1febae91e94'
            'afed2854f24565479063b854b22a21ec88673d9413fd3eb7a5b2a3b00f4dd64b'
            'd7a129a1d44c0a597fc36ce5b2ea6a98503bd2277642e946d25ffdf5520991ec'
            '19e72cd8d595fae5bd74a5206f5d938512e1183d4fed7abb1ec1be1d7efa5f88'
            '29e2e93b39405da649e93cdab0dc5ac0787f19447260821ff2da71d20caaa5f9'
            'bae29f58b7aee59109444960327e42c8b65031e5a627c6781f3dbdb2dffd7c16'
            'f2095b08bed08b23a6fe26112fcd679a2bee3f002eef077eb05d215ed1051bd8'
            '52684bebf6447be22618d2a04ff37623ec92f9d8ccf6b6f972e5bcbcfee90d69'
            '4459944b63dc083107280f5d7375c69746bf80a09416a4a4909a100e58e5a33a'
            '83a8faf6a47954075f97a2d555048e2a6689c38603b2ca00150157bf645f4593'
            'c94368b24506770767d003e5bcba589a8e402e489c240ee52453bf3ac7e9b5fa')

package() {
  install -Dm644 Noto*.tt[fc] -t "$pkgdir"/usr/share/fonts/noto
  install -Dm644 noto-fonts-license "$pkgdir"/usr/share/licenses/noto-fonts/LICENSE

  # Install fontconfig files
  install -Dm644 "$srcdir"/*.conf -t "$pkgdir"/usr/share/fontconfig/conf.avail/
  install -d "$pkgdir"/usr/share/fontconfig/conf.default
  ln -rs "$pkgdir"/usr/share/fontconfig/conf.avail/* "$pkgdir"/usr/share/fontconfig/conf.default
}
