import os
B='/xezinem-web';M='support.xezinem@gmail.com';D='2026-12-28'
ML=f'<a href="mailto:{M}">{M}</a>'
EULA='<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Apple EULA</a>'
P=['','privacy','terms','support'];LN={'az':'Azərbaycanca','en':'English','ru':'Русский'}
def url(l,p): return B+'/'+('' if l=='az' else l+'/')+(p+'/' if p else '')
T={}
T['az']=dict(skip='Məzmuna keç',nav=['Ana səhifə','Məxfilik','Şərtlər','Dəstək'],date='Qüvvəyə minmə tarixi',contact='Əlaqə',
home=('Xəzinəm: qızılınız indi nə qədərdir','Qızıllarınızı yazın, bu gün neçə manat olduğunu görün.',
'Qızılınız indi nə qədərdir?','Evdəki qızılları bir siyahıya yazın, bu gün neçə manat olduğunu və nə qədər qazandığınızı görün.','Tezliklə App Store-da.',
[('Hər gün yeni qiymət','Qiymətlər Azərbaycan Mərkəzi Bankının gündəlik məzənnəsindən hesablanır.'),
('Hər əyar üçün','999, 750, 585 və digər əyarlar: çəkini yazın, dəyərini görün.'),
('Qiyməti bilmirsiniz? Olar','Hədiyyə və köhnə qızıllar üçün alış günü bəsdir, qiyməti özümüz tapırıq. Gün də yadınızda deyilsə, boş qoyun.'),
('Hesabsız da işləyir','Daxil olmasanız, qızıl siyahınız yalnız telefonunuzda qalır.')]),
privacy=('Məxfilik siyasəti','Xəzinəm hansı məlumatı saxlayır və niyə.',[
('Qısaca','<ul><li>Hesabsız istifadə etsəniz, qızıl siyahınız yalnız telefonunuzda qalır.</li><li>Hesabla daxil olsanız, siyahınız serverimizdə saxlanılır ki, telefon dəyişəndə itməsin.</li><li>Əşyaların şəkilləri yalnız özünüz açsanız serverdə saxlanılır.</li><li>Reklam yoxdur. Məlumatlarınızı satmırıq və sizi başqa tətbiqlərdə izləmirik.</li><li>Hesabınızı və məlumatlarınızı istənilən vaxt tətbiqdən silə bilərsiniz.</li></ul>'),
('Məsul şəxs',f'<p>Xəzinəm App Store səhifəsində adı göstərilən developer tərəfindən dərc olunur. Məxfiliklə bağlı sualları yazın: {ML}.</p>'),
('Hesab','<p>Apple və ya Google ilə daxil olanda onlardan hesab nömrənizi, e-poçtunuzu və paylaşsanız, adınızı alırıq. Apple-ın «E-poçtu gizlət» seçimi də işləyir. Parolunuzu görmürük və saxlamırıq. Bu məlumat yalnız sizi tanımaq və siyahınızı qorumaq üçündür.</p>'),
('Qızıl siyahınız','<p>Yazdıqlarınız: əşyanın növü, adı, qeydi, çəkisi, əyarı, alış tarixi və qiyməti. Hesabınız varsa, onlar siyahını saxlamaq və telefonlarınız arasında eyni göstərmək üçün serverimizə göndərilir. Hesabsız istifadədə siyahı serverə göndərilmir. Alış gününün qiymətini tapmaq üçün tətbiq serverdən yalnız həmin tarixin məzənnəsini soruşur.</p>'),
('Şəkillər','<p>Əşyaya qoyduğunuz şəkil telefonunuzda qalır. Profildə «Şəkilləri hesabda saxla» açarını özünüz yandırsanız, əşyaların şəkilləri hesabınıza bağlı şəkildə serverimizə də yazılır. Məqsəd yalnız onları yeni telefonunuza qaytarmaqdır. Hər telefon ayrıca soruşur: bunu başqa telefonda yandırmısınızsa, siz bu telefonda da razılaşana qədər ondan əşya şəkli göndərilmir və ona gəlmir. Göndərməzdən əvvəl çəkiliş yeri və kameranın digər qeydləri şəkildən silinir. Tətbiqdə onları yalnız siz görürsünüz; serveri idarə edən şəxsin isə texniki olaraq çıxışı var. Açarı söndürəndə serverdəki bütün nüsxələr silinir. Əşyanı, hesabı və ya açarın yandırıldığı telefonda şəkli siləndə də onun nüsxəsi silinir.</p>'),
('Yalnız telefonunuzda qalanlar','<p>Qəbz və sertifikat şəkilləri, borc qızıl qeydləri, hədiyyə dəftəri və yığımların adları, məqsədləri serverimizə göndərilmir, hesabla daxil olsanız da. Yığıma qoyduğunuz qızılın özü isə siyahınızın bir hissəsidir. Bu bölmələrdə başqa adamların adını yazırsınızsa, o adlar da telefonda qalır. PDF və ya şəkil paylaşanda onu kimə göndərdiyinizi özünüz seçirsiniz; PDF-də qəbzlərdə yazılan ad və qiymət də görünür.</p>'),
('İstifadə statistikası','<p>Siz razılıq verənə qədər statistika söndürülüdür. Tətbiqi ilk dəfə açanda bunu bir dəfə soruşuruq: «Razıyam» və ya «Xeyr». İlk ekranları keçsəniz, statistika söndürülü qalır. Seçiminizi istənilən vaxt Profildə dəyişə bilərsiniz.</p><p>Razı olsanız, tətbiqi yaxşılaşdırmaq üçün onun və ekranlarının nə qədər açıq qaldığını, tətbiqin versiyasını və dilini sayırıq. Bu, təsadüfi quraşdırma nömrəsinə və daxil olmusunuzsa, hesabınıza bağlıdır. Tanışlıq ekranını görməyiniz, daxil olmağınız və ya hesabsız davam etməyiniz, ilk qızılı yazmağınız və qiymət xəbərdarlığı qurmağınız yalnız “bəli/yox” kimi qeyd olunur. Nə qədər qızılınız olduğu, onun çəkisi və dəyəri statistikaya yazılmır. Ayrı-ayrı açılışlar 90 gün, gündəlik cəmlər 400 gün saxlanılır.</p>'),
('Xəbərdarlıq və sorğular','<p>Qiymət xəbərdarlığı qursanız, seçdiyiniz qiymət və istiqamət, tətbiqin dili və cihazın bildiriş nömrəsi saxlanılır; daxil olmusunuzsa, hesabınıza bağlanır. Bunlar yalnız bildirişi göndərmək üçündür. Bildirişin mətni (qiymət və seçdiyiniz hədd) Apple vasitəsilə çatdırılır, qızılınızın miqdarı orada olmur. Xəbərdarlığı söndürəndə və ya hesabı siləndə bu məlumat silinir. Bildiriş icazəsini telefonun Ayarlarında geri alsanız, tətbiqin növbəti açılışında silinir. Hesabı siləndən sonra telefonda xəbərdarlıq açıq qalıbsa, o, hesabsız davam edir; istəmirsinizsə, söndürün. Borc və zəkat xatırlatmalarını telefonun özü qurur, serverə göndərilmir. Tətbiqdəki sorğulara cavab versəniz, cavablarınız da saxlanılır. Hər ikisi istəyə bağlıdır.</p>'),
('Təhlükəsizlik','<p>Telefonla server arasındakı bağlantı şifrələnir. Sui-istifadənin qarşısını almaq üçün IP ünvanınızdan alınan şifrələnmiş iz qısa müddət saxlanılır, ünvanın özü saxlanılmır.</p>'),
('Kimlərlə paylaşılır','<p>Məlumatlarınızı satmırıq. Yalnız xidmətin işləməsi üçün lazım olanlar iştirak edir: server Avropa İttifaqında Contabo şirkətindədir, giriş Apple və ya Google vasitəsilədir, bildirişlər Apple vasitəsilə göndərilir. Onlara yalnız işləri üçün lazım olan məlumat verilir. Yalnız məlumatlarınızı bu siyasətdə yazılanla eyni və ya bərabər səviyyədə qoruyan xidmətlərlə işləyirik. Qanun tələb edərsə, səlahiyyətli orqanlara məlumat verməli ola bilərik.</p>'),
('Məlumatlarınızı silmək','<p>Tətbiqdə Profil → Hesabı sil seçin. Hesabınız, siyahınız, şəkilləriniz, xəbərdarlıqlarınız və statistikanız serverdən silinir. Ehtiyat nüsxələrdə qalan məlumat orada təxminən iki həftə qala bilər. Hesabsız istifadə edirsinizsə, siyahını silmək üçün tətbiqi silin.</p>'),
('iCloud nüsxəsi','<p>iPhone-unuzun ehtiyat nüsxəsini çıxarırsınızsa, telefondakı siyahı da ora düşə bilər. Bunu Apple edir, bizim ona çıxışımız yoxdur.</p>'),
('Hüquqlarınız',f'<p>Məlumatlarınızı görmək, düzəltmək, silmək və ya nüsxəsini almaq üçün yazın: {ML}. Yaşadığınız yerdəki məlumatların qorunması orqanına da şikayət edə bilərsiniz.</p>'),
('Uşaqlar','<p>Xəzinəm 13 yaşdan kiçik uşaqlar üçün nəzərdə tutulmayıb.</p>'),
('Bu sayt','<p>Bu saytda cookie və izləyici yoxdur. Sayt GitHub-da yerləşir və o, IP ünvanı kimi texniki qeydləri öz siyasətinə uyğun saxlaya bilər.</p>'),
('Dəyişikliklər','<p>Bu siyasət dəyişəndə yeni mətni burada dərc edir və tarixi yeniləyirik.</p>')]),
terms=('İstifadə şərtləri','Xəzinəm-in istifadə şərtləri.',[
('Razılaşma',f'<p>Xəzinəm-dən istifadə etməklə bu şərtlərlə və Apple-ın standart lisenziya müqaviləsi ({EULA}) ilə razılaşırsınız. Tətbiqin lisenziyası məsələsində ziddiyyət olarsa, Apple EULA üstündür. Apple bu şərtlərin tərəfi deyil.</p>'),
('Tətbiq nə edir','<p>Xəzinəm qızıl dəftəridir: sahib olduğunuz qızılı yazırsınız, o isə təxmini dəyərini göstərir. Tətbiqdə qızıl alınmır, satılmır və saxlanmaq üçün qəbul edilmir.</p>'),
('Qiymətlər təxminidir','<p>Hesablamalar Azərbaycan Mərkəzi Bankının dərc etdiyi məzənnəyə əsaslanır və qızılın çəkisi ilə əyarını nəzərə alır. İşçilik haqqı, daş-qaş və mağazanın marjası daxil deyil. Mağazanın təklif etdiyi qiymət fərqli ola bilər. Tətbiqdə göstərilən mağaza qiyməti aralığı da təxminidir və təklif deyil. Zəkat hesabı köməkçi hesabdır, dini hökm deyil. Mərkəzi Bank bu tətbiqin tərəfdaşı deyil.</p>'),
('Maliyyə məsləhəti deyil','<p>Göstərilən rəqəmlər yalnız məlumat üçündür. Alış və ya satış qərarını özünüz verirsiniz.</p>'),
('Hesabınız','<p>Yazdığınız məlumatın düzgünlüyünə və Apple və ya Google hesabınızın təhlükəsizliyinə siz cavabdehsiniz. Hesabı istənilən vaxt tətbiqdən silə bilərsiniz.</p>'),
('Qəbul edilən istifadə','<p>Tətbiqi və serveri sındırmağa cəhd etməyin və onlardan qanunsuz istifadə etməyin.</p>'),
('Qiymət','<p>Tətbiq pulsuzdur və tətbiqdaxili alış yoxdur.</p>'),
('Məsuliyyət','<p>Tətbiq qanunun icazə verdiyi həddə zəmanətsiz, olduğu kimi təqdim olunur. Bu həddə tətbiqdəki rəqəmlərə əsasən verilən qərarlardan yaranan zərərə görə məsuliyyət daşımırıq. Burada heç nə istehlakçı kimi qanuni hüquqlarınızı məhdudlaşdırmır.</p>'),
('Dəyişikliklər','<p>Tətbiqi və bu şərtləri dəyişə bilərik. Yeni mətn burada tarixi ilə dərc olunur.</p>'),
('Tətbiq olunan hüquq','<p>Bu şərtlər Azərbaycan Respublikasının qanunları ilə tənzimlənir; yaşadığınız yerdəki məcburi istehlakçı hüquqları qüvvədə qalır.</p>')]),
support=('Dəstək','Tez-tez verilən suallar və əlaqə.','Cavabı aşağıda tapın və ya bizə yazın.',[
('Qiymətlər haradandır?','Azərbaycan Mərkəzi Bankının məzənnəsindən. O, iş günləri yenilənir, ona görə həftəsonu və bayramda son iş gününün qiyməti görünür.'),
('Niyə mağazadakı qiymət fərqlidir?','Biz yalnız qızılın özünü hesablayırıq. Mağaza işçilik, daş və öz marjasını əlavə edir, alanda isə adətən daha az təklif edir.'),
('Alış qiymətini bilmirəm.','Alış gününü yazın, həmin günün məzənnəsini özümüz tapırıq. Gün də yadınızda deyilsə, boş qoyun: qızılın dəyəri hesablanacaq, amma ümumi qazanca daxil olmayacaq.'),
('Hesab lazımdır?','Xeyr. Hesab siyahının telefon dəyişəndə itməməsi və bir neçə telefonda eyni olması üçündür.'),
('İnternet olmayanda işləyir?','Bəli, son qiymətlə. Dəyişiklikləriniz internet gələndə hesaba göndərilir.'),
('Tətbiqdə qızıl almaq olar?','Xeyr, Xəzinəm yalnız dəftərdir.'),
('Hesabımı necə silim?','Profil → Hesabı sil. Serverdəki məlumatlarınız silinir və bunu geri qaytarmaq olmur.')],
f'E-poçt: {ML}. Azərbaycan, rus və ingilis dillərində cavab veririk. Parol və ya kart məlumatı yazmayın.'))
T['en']=dict(skip='Skip to content',nav=['Home','Privacy','Terms','Support'],date='Effective date',contact='Contact',
home=('Xəzinəm: what is your gold worth now','Write down your gold and see what it is worth in manat today.',
'What is your gold worth now?','Put the gold you own in one list and see what it is worth today and how much it has gained.','Coming soon to the App Store.',
[('A new price every day','Prices are worked out from the daily rate of the Central Bank of Azerbaijan.'),
('For every purity','999, 750, 585 and others: enter the weight, see the value.'),
('Do not know the price? Fine','For gifts and old pieces the day of purchase is enough, we find the price. If you do not remember the day either, leave it empty.'),
('Works without an account','If you do not sign in, your gold list stays on your phone only.')]),
privacy=('Privacy policy','What Xəzinəm stores and why.',[
('In short','<ul><li>Without an account, your gold list stays on your phone only.</li><li>If you sign in, your list is stored on our server so that it survives a change of phone.</li><li>Photos of your items are stored on the server only if you turn that on.</li><li>No advertising. We do not sell your data and do not track you in other apps.</li><li>You can delete your account and data in the app at any time.</li></ul>'),
('Who is responsible',f'<p>Xəzinəm is published by the developer named on its App Store page. For any question about privacy write to {ML}.</p>'),
('Account','<p>When you sign in with Apple or Google we receive your account identifier, your e-mail address and, if you share it, your name. Apple’s “Hide My Email” works too. We never see or store your password. We use this only to recognise you and protect your list.</p>'),
('Your gold list','<p>What you enter: the type, name, note, weight, purity, purchase date and price of an item. If you have an account, it is sent to our server to keep the list and show the same one on your phones. Without an account the list is not sent. To find the price on a purchase day, the app asks the server only for the rate of that date.</p>'),
('Photos','<p>A photo you add to an item stays on your phone. If you turn on keeping photos in your account in Profile, the item photos are also stored on our server, linked to your account. The only purpose is to bring them back on a new phone. Each phone asks separately: if you turned this on on another phone, this phone neither sends nor receives item photos until you agree on it too. The place and other camera details are removed from a photo before it is sent. In the app only you can see them; the person who runs the server does have technical access. Turning this off deletes all the copies on the server. A copy is also deleted when you delete the item, your account, or the photo itself on a phone where this is on.</p>'),
('What stays on your phone','<p>Photos of receipts and certificates, records of lent and borrowed gold, the gift book and the names and goals of savings are not sent to our server, even if you sign in. The gold you put into savings is itself part of your list. If you write other people’s names in these places, those names stay on the phone too. When you share a PDF or a picture, you choose who gets it; the PDF also shows the names and prices written on receipts.</p>'),
('Usage statistics','<p>Statistics are off until you agree. We ask once, when you first open the app: “I agree” or “No”. If you skip the first screens, statistics stay off. You can change your choice in Profile at any time.</p><p>If you agree, to improve the app we count how long it and its screens stay open, the app version and the language. This is linked to a random installation number and, if you are signed in, to your account. Whether you saw the welcome screen, signed in or continued without an account, added a first piece of gold and set a price alert is recorded only as yes or no. How much gold you have, its weight and its value are never part of it. Single sessions are kept for 90 days, daily totals for 400 days.</p>'),
('Alerts and questions','<p>If you set a price alert, we store the price and direction you chose, the language of the app and the notification token of the device, linked to your account if you are signed in. They are used only to send the notification. Its text (the price and your threshold) is delivered through Apple and never says how much gold you have. The data is deleted when you turn the alert off or delete your account. If you withdraw the permission in the phone’s Settings, it is deleted the next time the app opens. If an alert is still on in the phone after you delete your account, it goes on without an account; turn it off if you do not want it. Reminders about lent gold and zakat are made by the phone itself and are not sent to the server. If you answer a question in the app, we store the answer. Both are optional.</p>'),
('Security','<p>The connection between the phone and the server is encrypted. To prevent abuse, a keyed hash of your IP address is kept for a short time, not the address itself.</p>'),
('Who receives data','<p>We do not sell your data. Only those needed to run the service take part: the server is hosted by Contabo in the European Union, sign-in goes through Apple or Google, and notifications are sent through Apple. They get only the data their part of the work needs. We work only with services that give your data the same or equal protection as this policy. We may have to give information to authorities if the law requires it.</p>'),
('Deleting your data','<p>In the app choose Profile → Delete account. Your account, list, photos, alerts and statistics are deleted from the server. Data in backups can remain there for about two weeks. If you use the app without an account, delete the app to delete the list.</p>'),
('iCloud backup','<p>If you back up your iPhone, the list on the phone may be part of the backup. Apple does this; we have no access to it.</p>'),
('Your rights',f'<p>To see, correct, delete or receive a copy of your data, write to {ML}. You can also complain to the data protection authority where you live.</p>'),
('Children','<p>Xəzinəm is not meant for children under 13.</p>'),
('This site','<p>This site has no cookies or trackers. It is hosted on GitHub, which may keep technical logs such as IP addresses under its own policy.</p>'),
('Changes','<p>When this policy changes we publish the new text here and update the date.</p>')]),
terms=('Terms of use','The terms of use of Xəzinəm.',[
('Agreement',f'<p>By using Xəzinəm you agree to these terms and to Apple’s standard licence agreement ({EULA}). If they conflict about the licence of the app, the Apple EULA prevails. Apple is not a party to these terms.</p>'),
('What the app does','<p>Xəzinəm is a gold notebook: you write down the gold you own and it shows an estimate of its value. The app does not buy, sell or hold gold.</p>'),
('Values are estimates','<p>They are based on the rate published by the Central Bank of Azerbaijan and take the weight and purity into account. Workmanship, stones and shop margins are not included. A shop may offer a different price. The range of shop prices shown in the app is also an estimate, not an offer. The zakat figure is a helping calculation, not a religious ruling. The Central Bank is not a partner of this app.</p>'),
('Not financial advice','<p>The figures are for information only. You make your own decisions to buy or sell.</p>'),
('Your account','<p>You are responsible for what you enter and for the security of your Apple or Google account. You can delete the account in the app at any time.</p>'),
('Acceptable use','<p>Do not try to break into the app or the server, and do not use them unlawfully.</p>'),
('Price','<p>The app is free and has no in-app purchases.</p>'),
('Liability','<p>As far as the law allows, the app is provided as is, without warranty, and we are not liable for losses from decisions based on its figures. Nothing here limits your statutory rights as a consumer.</p>'),
('Changes','<p>We may change the app and these terms. The new text is published here with its date.</p>'),
('Governing law','<p>These terms are governed by the laws of the Republic of Azerbaijan; mandatory consumer rights where you live still apply.</p>')]),
support=('Support','Common questions and contact.','Find the answer below or write to us.',[
('Where do the prices come from?','From the rate of the Central Bank of Azerbaijan. It changes on working days, so at weekends and on holidays you see the price of the last working day.'),
('Why is the shop’s price different?','We count only the gold itself. A shop adds workmanship, stones and its margin, and usually offers less when it buys.'),
('I do not know what I paid.','Enter the day of purchase and we find that day’s rate. If you do not remember the day, leave it empty: the item’s value is counted, but it is left out of the total gain.'),
('Do I need an account?','No. An account keeps the list when you change phones and shows the same list on several phones.'),
('Does it work offline?','Yes, with the last price. Your changes are sent to the account when you are online again.'),
('Can I buy gold in the app?','No, Xəzinəm is only a notebook.'),
('How do I delete my account?','Profile → Delete account. Your data on the server is deleted and this cannot be undone.')],
f'E-mail: {ML}. We answer in Azerbaijani, Russian and English. Please do not send passwords or card details.'))
T['ru']=dict(skip='К содержанию',nav=['Главная','Конфиденциальность','Условия','Поддержка'],date='Дата вступления в силу',contact='Контакты',
home=('Xəzinəm: сколько сейчас стоит ваше золото','Запишите своё золото и узнайте, сколько оно стоит сегодня в манатах.',
'Сколько сейчас стоит ваше золото?','Соберите своё золото в один список и смотрите, сколько оно стоит сегодня и насколько подорожало.','Скоро в App Store.',
[('Новая цена каждый день','Цены рассчитываются по ежедневному курсу Центрального банка Азербайджана.'),
('Для любой пробы','999, 750, 585 и другие: введите вес и увидите стоимость.'),
('Не знаете цену? Не страшно','Для подарков и старых вещей достаточно дня покупки, цену найдём сами. Если не помните и день, оставьте поле пустым.'),
('Работает без аккаунта','Если не входить, список золота остаётся только на вашем телефоне.')]),
privacy=('Политика конфиденциальности','Что хранит Xəzinəm и зачем.',[
('Коротко','<ul><li>Без аккаунта список золота остаётся только на вашем телефоне.</li><li>Если вы вошли, список хранится на нашем сервере, чтобы не пропасть при смене телефона.</li><li>Фото изделий хранятся на сервере, только если вы сами это включите.</li><li>Рекламы нет. Мы не продаём данные и не отслеживаем вас в других приложениях.</li><li>Аккаунт и данные можно удалить в приложении в любой момент.</li></ul>'),
('Кто отвечает',f'<p>Xəzinəm публикует разработчик, указанный на странице приложения в App Store. По вопросам конфиденциальности пишите: {ML}.</p>'),
('Аккаунт','<p>При входе через Apple или Google мы получаем идентификатор аккаунта, адрес e-mail и, если вы им поделились, имя. Функция Apple «Скрыть e-mail» тоже работает. Пароль мы не видим и не храним. Эти данные нужны только чтобы узнать вас и защитить ваш список.</p>'),
('Ваш список золота','<p>То, что вы вводите: вид, название, заметка, вес, проба, дата и цена покупки. Если есть аккаунт, это отправляется на наш сервер, чтобы сохранить список и показывать его на ваших телефонах. Без аккаунта список не отправляется. Чтобы найти цену на день покупки, приложение запрашивает у сервера только курс на эту дату.</p>'),
('Фотографии','<p>Фото, которое вы добавили к изделию, остаётся на телефоне. Если вы сами включите в Профиле хранение фото в аккаунте, фото изделий сохраняются и на нашем сервере, с привязкой к аккаунту. Цель одна: вернуть их на новом телефоне. Каждый телефон спрашивает отдельно: если вы включили это на другом телефоне, этот не отправляет и не получает фото изделий, пока вы не согласитесь и на нём. '
 'Перед отправкой из фото удаляются место съёмки и другие данные камеры. В приложении их видите только вы; у того, кто управляет сервером, технический доступ есть. '
 'Когда вы выключаете эту функцию, все копии на сервере удаляются. Копия удаляется и тогда, когда вы удаляете изделие, аккаунт или само фото на телефоне, где функция включена.</p>'),
('Что остаётся только на телефоне','<p>Фото чеков и сертификатов, записи о золоте в долг, книга подарков, а также названия и цели накоплений не отправляются на наш сервер, даже если вы вошли в аккаунт. '
 'Само золото в накоплениях является частью вашего списка. Если вы пишете там имена других людей, они тоже остаются на телефоне. '
 'Когда вы делитесь PDF или картинкой, получателя выбираете вы; в PDF видны и имена и цены, указанные на чеках.</p>'),
('Статистика использования','<p>Статистика выключена, пока вы не согласитесь. Мы спрашиваем один раз, при первом открытии приложения: «Разрешаю» или «Нет». Если вы пропустите первые экраны, статистика останется выключенной. Изменить выбор можно в любой момент в Профиле.</p>'
 '<p>Если вы согласитесь, мы считаем, сколько времени открыты приложение и его экраны, а также версию и язык. Это нужно, чтобы улучшать приложение. Данные связаны со случайным номером установки и, если вы вошли, с аккаунтом. Увидели ли вы приветственный экран, вошли или продолжили без аккаунта, добавили первое золото и настроили уведомление о цене, записывается только как «да» или «нет». '
 'Количество золота, его вес и стоимость в статистику не попадают. Отдельные сеансы хранятся 90 дней, дневные итоги 400 дней.</p>'),
('Уведомления и опросы','<p>Если вы настроите уведомление о цене, мы храним выбранную цену и направление, язык приложения и токен уведомлений устройства; если вы вошли, они связаны с аккаунтом. '
 'Они нужны только для отправки уведомления. Его текст (цена и ваш порог) доставляется через Apple, и количества вашего золота в нём нет. Эти данные удаляются, когда вы выключаете уведомление или удаляете аккаунт. Если вы отзовёте разрешение в Настройках телефона, они удаляются при следующем открытии приложения. '
 'Если после удаления аккаунта уведомление на телефоне осталось включённым, оно работает без аккаунта; выключите его, если оно не нужно. Напоминания о долгах и закяте создаёт сам телефон, на сервер они не отправляются. Если ответите на вопрос в приложении, храним ответ. И то и другое по желанию.</p>'),
('Безопасность','<p>Соединение телефона с сервером зашифровано. Для защиты от злоупотреблений недолго хранится хеш вашего IP-адреса с секретным ключом, но не сам адрес.</p>'),
('Кому передаются данные','<p>Мы не продаём данные. Участвуют только те, кто нужен для работы: сервер размещён у компании Contabo в Европейском союзе, вход выполняется через Apple или Google, уведомления отправляются через Apple. Они получают только те данные, которые нужны для их части работы. Мы работаем только с сервисами, которые обеспечивают вашим данным такую же или равную защиту, как описано в этой политике. По требованию закона мы можем быть обязаны передать сведения государственным органам.</p>'),
('Удаление данных','<p>В приложении выберите Профиль → Удалить аккаунт. Аккаунт, список, фото, уведомления и статистика удаляются с сервера. В резервных копиях данные могут оставаться около двух недель. Если вы пользуетесь без аккаунта, удалите приложение, чтобы удалить список.</p>'),
('Копия в iCloud','<p>Если вы делаете резервную копию iPhone, список с телефона может в неё попасть. Это делает Apple, у нас нет к ней доступа.</p>'),
('Ваши права',f'<p>Чтобы посмотреть, исправить, удалить данные или получить их копию, напишите: {ML}. Вы также можете подать жалобу в орган по защите данных по месту жительства.</p>'),
('Дети','<p>Xəzinəm не предназначен для детей младше 13 лет.</p>'),
('Этот сайт','<p>На сайте нет cookie и трекеров. Он размещён на GitHub, который может хранить технические записи, например IP-адреса, по своей политике.</p>'),
('Изменения','<p>Когда политика меняется, мы публикуем новый текст здесь и обновляем дату.</p>')]),
terms=('Условия использования','Условия использования Xəzinəm.',[
('Соглашение',f'<p>Пользуясь Xəzinəm, вы соглашаетесь с этими условиями и стандартным лицензионным соглашением Apple ({EULA}). При противоречии в вопросах лицензии действует Apple EULA. Apple не является стороной этих условий.</p>'),
('Что делает приложение','<p>Xəzinəm — это тетрадь для золота: вы записываете своё золото, а она показывает примерную стоимость. Приложение не покупает, не продаёт и не хранит золото.</p>'),
('Стоимость примерная','<p>Расчёт основан на курсе, который публикует Центральный банк Азербайджана, и учитывает вес и пробу. Работа мастера, камни и наценка магазина не входят. Магазин может предложить другую цену. Диапазон цен магазинов в приложении тоже примерный и не является предложением. Расчёт закята вспомогательный и не является религиозным заключением. Центральный банк не является партнёром приложения.</p>'),
('Не финансовый совет','<p>Цифры даны только для информации. Решение о покупке или продаже принимаете вы.</p>'),
('Ваш аккаунт','<p>Вы отвечаете за введённые данные и безопасность своего аккаунта Apple или Google. Аккаунт можно удалить в приложении в любой момент.</p>'),
('Допустимое использование','<p>Не пытайтесь взломать приложение или сервер и не используйте их незаконно.</p>'),
('Цена','<p>Приложение бесплатное, встроенных покупок нет.</p>'),
('Ответственность','<p>В пределах, разрешённых законом, приложение предоставляется как есть, без гарантий, и мы не отвечаем за убытки от решений, принятых по его цифрам. Ничто здесь не ограничивает ваши законные права потребителя.</p>'),
('Изменения','<p>Мы можем менять приложение и эти условия. Новый текст публикуется здесь с датой.</p>'),
('Применимое право','<p>Условия регулируются законами Азербайджанской Республики; обязательные права потребителей по месту вашего жительства сохраняются.</p>')]),
support=('Поддержка','Частые вопросы и контакты.','Найдите ответ ниже или напишите нам.',[
('Откуда цены?','Из курса Центрального банка Азербайджана. Он обновляется по рабочим дням, поэтому в выходные и праздники видна цена последнего рабочего дня.'),
('Почему в магазине цена другая?','Мы считаем только само золото. Магазин добавляет работу, камни и наценку, а при покупке у вас обычно предлагает меньше.'),
('Я не знаю, сколько заплатил(а).','Введите день покупки, и мы найдём курс на этот день. Если не помните день, оставьте пустым: стоимость будет учтена, но в общую прибыль вещь не войдёт.'),
('Нужен ли аккаунт?','Нет. Аккаунт сохраняет список при смене телефона и показывает его на нескольких телефонах.'),
('Работает без интернета?','Да, с последней ценой. Изменения отправятся в аккаунт, когда появится интернет.'),
('Можно купить золото в приложении?','Нет, Xəzinəm — это только тетрадь.'),
('Как удалить аккаунт?','Профиль → Удалить аккаунт. Данные на сервере удаляются, вернуть их нельзя.')],
f'E-mail: {ML}. Отвечаем на азербайджанском, русском и английском. Не присылайте пароли и данные карт.'))
for l,t in T.items():
  for i,p in enumerate(P):
    if p=='':
      title,desc,h,lead,soon,pts=t['home']
      body=f'<h1>{h}</h1>\n<p class="lead">{lead}</p>\n<p class="note">{soon}</p>\n<ul class="points">'+''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a,b in pts)+'</ul>'
    elif p=='support':
      h,desc,lead,qs,con=t['support'];title=h+' | Xəzinəm'
      body=f'<h1>{h}</h1>\n<p class="lead">{lead}</p>\n'+'\n'.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in qs)+f'\n<h2>{t["contact"]}</h2>\n<p>{con}</p>'
    else:
      h,desc,secs=t[p];title=h+' | Xəzinəm'
      body=f'<h1>{h}</h1>\n<p class="meta">{t["date"]}: {D}</p>\n'+'\n'.join(f'<h2>{a}</h2>\n{b}' for a,b in secs)+f'\n<h2>{t["contact"]}</h2>\n<p>{ML}</p>'
    nav=''.join(f'<li><a href="{url(l,q)}"'+(' aria-current="page"' if q==p else '')+f'>{t["nav"][j]}</a></li>' for j,q in enumerate(P))
    langs=''.join(f'<a href="{url(k,p)}" hreflang="{k}" lang="{k}"'+(' aria-current="true"' if k==l else '')+f'>{v}</a>' for k,v in LN.items())
    alt=''.join(f'<link rel="alternate" hreflang="{k}" href="{url(k,p)}">' for k in LN)
    foot=''.join(f'<li><a href="{url(l,q)}">{t["nav"][j+1]}</a></li>' for j,q in enumerate(P[1:]))
    out=f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="{B}/assets/icon.png" type="image/png">
<link rel="stylesheet" href="{B}/assets/style.css">
{alt}
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<div class="wrap">
<header>
<div class="top">
<a class="brand" href="{url(l,'')}">Xəzinəm</a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
</div>
<div class="langs" role="group" aria-label="Language">{langs}</div>
</header>
<main id="main">
{body}
</main>
<footer>
<ul>{foot}</ul>
<p>Xəzinəm. {t['contact']}: {ML}</p>
</footer>
</div>
</body>
</html>
'''
    f=url(l,p)[len(B)+1:]+'index.html';os.makedirs(os.path.dirname(f) or '.',exist_ok=True);open(f,'w').write(out)
