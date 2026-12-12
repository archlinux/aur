pkgname=klc
pkgver=1.0.4
pkgrel=1
pkgdesc='Fixes text typed in the wrong keyboard layout and common typos'
arch=('any')
url='https://github.com/SatoshiMota/klc'
license=('MIT' 'OFL-1.1' 'LicenseRef-KLC-data')
depends=('nodejs' 'qt6-declarative')
optdepends=('wl-clipboard: clipboard on Wayland without Klipper'
            'xclip: clipboard on X11'
            'libnotify: desktop notifications')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b36ef28e8e65c15288041aa050c30da4a9881834830423aa2578fc50d33e0763')

package() {
  cd "$pkgname-$pkgver"
  install -dm755 "$pkgdir/usr/lib/klc" "$pkgdir/usr/bin" "$pkgdir/usr/share/applications"
  cp -r klc.js ui langs "$pkgdir/usr/lib/klc/"
  install -Dm644 ui/klc.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/klc.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/klc/LICENSE"
  install -Dm644 LICENSE-THIRD-PARTY.txt "$pkgdir/usr/share/licenses/klc/third-party.txt"
  cat > "$pkgdir/usr/bin/klc" << 'EOF'
#!/bin/sh
if command -v node > /dev/null 2>&1; then
  exec node /usr/lib/klc/klc.js "$@"
fi
exec nodejs /usr/lib/klc/klc.js "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/klc"
  cat > "$pkgdir/usr/share/applications/klc.qml.desktop" << 'EOF'
[Desktop Entry]
Type=Application
Name=KLC
GenericName=Keyboard layout and spelling fixer
GenericName[ar]=تصحيح التخطيط والإملاء
GenericName[az]=Düzüm və orfoqrafiya düzəldicisi
GenericName[be]=Выпраўленне раскладкі і арфаграфіі
GenericName[bg]=Поправка на подредбата и правописа
GenericName[cs]=Oprava rozložení a pravopisu
GenericName[de]=Layout- und Rechtschreibkorrektur
GenericName[el]=Διόρθωση διάταξης και ορθογραφίας
GenericName[es]=Corrector de distribución y ortografía
GenericName[et]=Paigutuse ja õigekirja parandaja
GenericName[fa]=اصلاح چیدمان و املا
GenericName[fr]=Correcteur de disposition et d'orthographe
GenericName[he]=תיקון פריסה ואיות
GenericName[hr]=Ispravak rasporeda i pravopisa
GenericName[hu]=Kiosztás- és helyesírás-javító
GenericName[hy]=Դասավորության և ուղղագրության ուղղում
GenericName[it]=Correttore di layout e ortografia
GenericName[ka]=განლაგებისა და მართლწერის გასწორება
GenericName[kk]=Пернетақта мен емлені түзету
GenericName[lt]=Išdėstymo ir rašybos taisymas
GenericName[lv]=Izkārtojuma un pareizrakstības labošana
GenericName[mk]=Поправка на распоредот и правописот
GenericName[pl]=Korektor układu i pisowni
GenericName[pt]=Corretor de layout e ortografia
GenericName[ro]=Corector de aranjament și ortografie
GenericName[ru]=Исправление раскладки и орфографии
GenericName[sk]=Oprava rozloženia a pravopisu
GenericName[sl]=Popravljanje razporeditve in črkovanja
GenericName[sr]=Исправка распореда и правописа
GenericName[th]=แก้ผังแป้นพิมพ์และการสะกด
GenericName[tr]=Klavye düzeni ve yazım düzeltici
GenericName[uk]=Виправлення розкладки й орфографії
GenericName[ur]=لے آؤٹ اور املا کی درستی
GenericName[uz]=Klaviatura va imloni tuzatish
GenericName[vi]=Sửa bố cục và chính tả
Comment=Fixes the keyboard layout, typos and punctuation in copied text
Comment[ar]=يصحح تخطيط لوحة المفاتيح والأخطاء الإملائية وعلامات الترقيم في النص المنسوخ
Comment[az]=Kopyalanmış mətndə klaviatura düzümünü, yazı səhvlərini və durğu işarələrini düzəldir
Comment[be]=Раскладка, памылкі і знакі прыпынку ў скапіраваным тэксце
Comment[bg]=Поправя клавиатурната подредба, правописа и пунктуацията в копиран текст
Comment[cs]=Opravuje rozložení klávesnice, překlepy a interpunkci ve zkopírovaném textu
Comment[de]=Korrigiert Tastaturlayout, Tippfehler und Zeichensetzung in kopiertem Text
Comment[el]=Διορθώνει τη διάταξη πληκτρολογίου, τα τυπογραφικά λάθη και τη στίξη σε αντιγραμμένο κείμενο
Comment[es]=Corrige la distribución del teclado, las erratas y la puntuación del texto copiado
Comment[et]=Parandab kopeeritud tekstis klaviatuuripaigutuse, trükivead ja kirjavahemärgid
Comment[fa]=چیدمان صفحه‌کلید، غلط‌های تایپی و نشانه‌گذاری را در متن کپی‌شده اصلاح می‌کند
Comment[fr]=Corrige la disposition du clavier, les fautes de frappe et la ponctuation dans le texte copié
Comment[he]=מתקן פריסת מקלדת, שגיאות הקלדה ופיסוק בטקסט שהועתק
Comment[hr]=Ispravlja raspored tipkovnice, tipfelere i interpunkciju u kopiranom tekstu
Comment[hu]=Javítja a billentyűzetkiosztást, az elütéseket és az írásjeleket a másolt szövegben
Comment[hy]=Ուղղում է ստեղնաշարի դասավորությունը, տառասխալներն ու կետադրությունը պատճենված տեքստում
Comment[it]=Corregge il layout della tastiera, i refusi e la punteggiatura nel testo copiato
Comment[ka]=ასწორებს კლავიატურის განლაგებას, ბეჭდვის შეცდომებს და პუნქტუაციას დაკოპირებულ ტექსტში
Comment[kk]=Көшірілген мәтіндегі пернетақта тілін, қате теруді және тыныс белгілерін түзетеді
Comment[lt]=Taiso klaviatūros išdėstymą, rašymo klaidas ir skyrybą nukopijuotame tekste
Comment[lv]=Labo tastatūras izkārtojumu, drukas kļūdas un pieturzīmes nokopētajā tekstā
Comment[mk]=Го поправа распоредот на тастатурата, грешките и интерпункцијата во копиран текст
Comment[pl]=Poprawia układ klawiatury, literówki i interpunkcję w skopiowanym tekście
Comment[pt]=Corrige o layout do teclado, erros de digitação e pontuação no texto copiado
Comment[ro]=Corectează aranjamentul tastaturii, greșelile de tastare și punctuația din textul copiat
Comment[ru]=Раскладка, опечатки и запятые в скопированном тексте
Comment[sk]=Opravuje rozloženie klávesnice, preklepy a interpunkciu v skopírovanom texte
Comment[sl]=Popravi razporeditev tipkovnice, tipkarske napake in ločila v kopiranem besedilu
Comment[sr]=Исправља распоред тастатуре, грешке у куцању и интерпункцију у копираном тексту
Comment[th]=แก้ไขผังแป้นพิมพ์ คำพิมพ์ผิด และเครื่องหมายวรรคตอนในข้อความที่คัดลอก
Comment[tr]=Kopyalanan metinde klavye düzenini, yazım hatalarını ve noktalamayı düzeltir
Comment[uk]=Розкладка, друкарські помилки та розділові знаки в скопійованому тексті
Comment[ur]=کاپی کیے گئے متن میں کی بورڈ لے آؤٹ، ٹائپنگ کی غلطیاں اور رموزِ اوقاف درست کرتا ہے
Comment[uz]=Nusxalangan matndagi klaviatura tili, xatolar va tinish belgilarini tuzatadi
Comment[vi]=Sửa bố cục bàn phím, lỗi gõ và dấu câu trong văn bản đã sao chép
Exec=/usr/bin/klc
Icon=klc
Terminal=false
StartupNotify=false
StartupWMClass=klc.qml
X-KDE-Shortcuts=Meta+C
Categories=Utility;TextTools;
Keywords=keyboard;layout;spelling;typo;
Keywords[ar]=keyboard;layout;spelling;لوحة المفاتيح;إملاء;أخطاء;
Keywords[az]=keyboard;layout;spelling;klaviatura;orfoqrafiya;səhv;
Keywords[be]=keyboard;layout;spelling;раскладка;арфаграфія;памылкі;
Keywords[bg]=keyboard;layout;spelling;клавиатура;правопис;грешки;
Keywords[cs]=keyboard;layout;spelling;klávesnice;pravopis;překlep;
Keywords[de]=keyboard;layout;spelling;Tastatur;Rechtschreibung;Tippfehler;
Keywords[el]=keyboard;layout;spelling;πληκτρολόγιο;ορθογραφία;λάθη;
Keywords[es]=keyboard;layout;spelling;teclado;ortografía;errata;
Keywords[et]=keyboard;layout;spelling;klaviatuur;õigekiri;trükiviga;
Keywords[fa]=keyboard;layout;spelling;صفحه‌کلید;املا;غلط;
Keywords[fr]=keyboard;layout;spelling;clavier;orthographe;faute;
Keywords[he]=keyboard;layout;spelling;מקלדת;איות;שגיאות;
Keywords[hr]=keyboard;layout;spelling;tipkovnica;pravopis;tipfeler;
Keywords[hu]=keyboard;layout;spelling;billentyűzet;helyesírás;elütés;
Keywords[hy]=keyboard;layout;spelling;ստեղնաշար;ուղղագրություն;սխալ;
Keywords[it]=keyboard;layout;spelling;tastiera;ortografia;refuso;
Keywords[ka]=keyboard;layout;spelling;კლავიატურა;მართლწერა;შეცდომა;
Keywords[kk]=keyboard;layout;spelling;пернетақта;емле;қате;
Keywords[lt]=keyboard;layout;spelling;klaviatūra;rašyba;klaida;
Keywords[lv]=keyboard;layout;spelling;tastatūra;pareizrakstība;kļūda;
Keywords[mk]=keyboard;layout;spelling;тастатура;правопис;грешки;
Keywords[pl]=keyboard;layout;spelling;klawiatura;pisownia;literówka;
Keywords[pt]=keyboard;layout;spelling;teclado;ortografia;erro;
Keywords[ro]=keyboard;layout;spelling;tastatură;ortografie;greșeală;
Keywords[ru]=keyboard;layout;spelling;раскладка;орфография;опечатки;
Keywords[sk]=keyboard;layout;spelling;klávesnica;pravopis;preklep;
Keywords[sl]=keyboard;layout;spelling;tipkovnica;črkovanje;napaka;
Keywords[sr]=keyboard;layout;spelling;тастатура;правопис;грешке;
Keywords[th]=keyboard;layout;spelling;แป้นพิมพ์;การสะกด;พิมพ์ผิด;
Keywords[tr]=keyboard;layout;spelling;klavye;yazım;hata;
Keywords[uk]=keyboard;layout;spelling;розкладка;орфографія;помилки;
Keywords[ur]=keyboard;layout;spelling;کی بورڈ;املا;غلطی;
Keywords[uz]=keyboard;layout;spelling;klaviatura;imlo;xato;
Keywords[vi]=keyboard;layout;spelling;bàn phím;chính tả;lỗi gõ;
EOF
}
