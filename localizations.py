"""Project translations. Each new entry has a top line, link word(s) and bottom line.

The middle slot is optional. The visual lines join with spaces except for scripts
without word spacing. Spelling and line breaks here drive the SVGs and catalogue.
"""
from pathlib import Path

CORE = {
    'zh':       ('简体中文', '简体中文', '来自星星的弦乐'),
    'zh-Hant':  ('繁體中文', '繁体中文', '來自星星的弦樂'),
    'ja':       ('日本語', '日语', 'スターストリングスより'),
    'en':       ('English', '英语', 'Strings from the Stars'),
    'ru':       ('Русский', '俄语', 'Струны со звёзд'),
    'ko':       ('한국어', '韩语', '별에서 온 현악'),
    'de':       ('Deutsch', '德语', 'Saiten von den Sternen'),
    'it':       ('Italiano', '意大利语', 'Corde dalle stelle'),
    'fr':       ('Français', '法语', 'Cordes venues des étoiles'),
    'es':       ('Español', '西班牙语', 'Cuerdas de las estrellas'),
}

# New titles using the angular block alphabet.
BLOCK = {
    'pt': ('Português', '葡萄牙语', 'Cordas', 'das', 'estrelas'),
    'nl': ('Nederlands', '荷兰语', 'Snaren', 'van de', 'sterren'),
    'sv': ('Svenska', '瑞典语', 'Strängar', 'från', 'stjärnorna'),
    'da': ('Dansk', '丹麦语', 'Strenge', 'fra', 'stjernerne'),
    'nb': ('Norsk bokmål', '挪威语（书面挪威语）', 'Strenger', 'fra', 'stjernene'),
    'fi': ('Suomi', '芬兰语', 'Kieliä', '', 'tähdistä'),
    'is': ('Íslenska', '冰岛语', 'Strengir', 'frá', 'stjörnunum'),
    'et': ('Eesti', '爱沙尼亚语', 'Pillikeeled', '', 'tähtedelt'),
    'lv': ('Latviešu', '拉脱维亚语', 'Stīgas', 'no', 'zvaigznēm'),
    'lt': ('Lietuvių', '立陶宛语', 'Stygos', 'iš', 'žvaigždžių'),
    'pl': ('Polski', '波兰语', 'Struny', 'z', 'gwiazd'),
    'cs': ('Čeština', '捷克语', 'Struny', 'z', 'hvězd'),
    'sk': ('Slovenčina', '斯洛伐克语', 'Struny', 'z', 'hviezd'),
    'hu': ('Magyar', '匈牙利语', 'Húrok', 'a', 'csillagokról'),
    'sl': ('Slovenščina', '斯洛文尼亚语', 'Strune', 'z', 'zvezd'),
    'hr': ('Hrvatski', '克罗地亚语', 'Žice', 'sa', 'zvijezda'),
    'sr': ('Српски', '塞尔维亚语（西里尔）', 'Жице', 'са', 'звезда'),
    'sr-Latn': ('Srpski', '塞尔维亚语（拉丁）', 'Žice', 'sa', 'zvezda'),
    'bg': ('Български', '保加利亚语', 'Струни', 'от', 'звездите'),
    'uk': ('Українська', '乌克兰语', 'Струни', 'із', 'зірок'),
    'be': ('Беларуская', '白俄罗斯语', 'Струны', 'з', 'зорак'),
    'ro': ('Română', '罗马尼亚语', 'Corzi', 'de la', 'stele'),
    'el': ('Ελληνικά', '希腊语', 'Χορδές', 'από τα', 'αστέρια'),
    'sq': ('Shqip', '阿尔巴尼亚语', 'Telat', 'nga', 'yjet'),
    'mk': ('Македонски', '马其顿语', 'Жици', 'од', 'ѕвездите'),
    'ca': ('Català', '加泰罗尼亚语', 'Cordes', 'de les', 'estrelles'),
    'cy': ('Cymraeg', '威尔士语', 'Tannau', 'o’r', 'sêr'),
    'ga': ('Gaeilge', '爱尔兰语', 'Téada', 'ó na', 'réaltaí'),
    'gd': ('Gàidhlig', '苏格兰盖尔语', 'Teudan', 'bho na', 'rionnagan'),
    'la': ('Latina', '拉丁语', 'Chordae', 'ex', 'stellis'),
    'mt': ('Malti', '马耳他语', 'Kordi', 'mill-', 'kwiekeb'),
    'eu': ('Euskara', '巴斯克语', 'Izarretatik', 'datozen', 'hariak'),
    'tr': ('Türkçe', '土耳其语', 'Yıldızlardan', 'gelen', 'teller'),
    'az': ('Azərbaycanca', '阿塞拜疆语', 'Ulduzlardan', 'gələn', 'simlər'),
    'ku': ('Kurdî', '库尔德语（库尔曼吉）', 'Têlên', 'ji', 'stêrkan'),
    'kk': ('Қазақша', '哈萨克语', 'Жұлдыздардан', 'келген', 'ішектер'),
    'uz': ('O‘zbekcha', '乌兹别克语', 'Yulduzlardan', 'kelgan', 'torlar'),
    'ky': ('Кыргызча', '吉尔吉斯语', 'Жылдыздардан', 'келген', 'кылдар'),
    'mn': ('Монгол', '蒙古语（西里尔）', 'Оддоос', 'ирсэн', 'чавхдас'),
    'tg': ('Тоҷикӣ', '塔吉克语', 'Торҳо', 'аз', 'ситораҳо'),
    'tk': ('Türkmençe', '土库曼语', 'Ýyldyzlardan', 'gelen', 'kirişler'),
    'vi': ('Tiếng Việt', '越南语', 'Dây đàn', 'từ những', 'vì sao'),
    'id': ('Bahasa Indonesia', '印度尼西亚语', 'Dawai', 'dari', 'bintang-bintang'),
    'jv': ('Basa Jawa', '爪哇语', 'Senar', 'saka', 'lintang-lintang'),
    'su': ('Basa Sunda', '巽他语', 'Senar', 'ti', 'béntang'),
    'ms': ('Bahasa Melayu', '马来语', 'Dawai', 'dari', 'bintang'),
    'fil': ('Filipino', '菲律宾语', 'Mga kuwerdas', 'mula sa', 'mga bituin'),
    'ceb': ('Sinugbuanon', '宿务语', 'Mga kuwerdas', 'gikan sa', 'mga bituon'),
    'sw': ('Kiswahili', '斯瓦希里语', 'Nyuzi', 'kutoka', 'nyotani'),
    'so': ('Soomaali', '索马里语', 'Xargo', 'ka yimid', 'xiddigaha'),
    'af': ('Afrikaans', '南非荷兰语', 'Snare', 'van die', 'sterre'),
    'zu': ('IsiZulu', '祖鲁语', 'Izintambo', 'ezivela', 'ezinkanyezini'),
    'xh': ('IsiXhosa', '科萨语', 'Iintambo', 'ezivela', 'ezinkwenkwezini'),
    'yo': ('Yorùbá', '约鲁巴语', 'Àwọn okùn', 'láti inú', 'àwọn ìràwọ̀'),
    'ha': ('Hausa', '豪萨语', 'Igiyoyi', 'daga', 'taurari'),
    'ig': ('Igbo', '伊博语', 'Ụdọ egwu', 'si na', 'kpakpando'),
    'mg': ('Malagasy', '马达加斯加语', 'Tady', 'avy amin’ny', 'kintana'),
    'rw': ('Ikinyarwanda', '卢旺达语', 'Imirya', 'iva ku', 'nyenyeri'),
    'sn': ('ChiShona', '绍纳语', 'Tambo', 'dzinobva', 'kunyeredzi'),
    'st': ('Sesotho', '南索托语', 'Likhoele', 'tse tsoang', 'linaleling'),
    'ny': ('Chichewa', '齐切瓦语', 'Zingwe', 'zochokera', 'ku nyenyezi'),
    'haw': ('ʻŌlelo Hawaiʻi', '夏威夷语', 'Nā kaula', 'mai nā', 'hōkū'),
    'mi': ('Te reo Māori', '毛利语', 'Ngā aho', 'mai i', 'ngā whetū'),
    'sm': ('Gagana Sāmoa', '萨摩亚语', 'Manoa', 'mai', 'fetū'),
    'ht': ('Kreyòl ayisyen', '海地克里奥尔语', 'Kòd', 'ki soti nan', 'zetwal yo'),
}

# Script, word boundaries and phonetic marks are resolved before fitting.
# Each line keeps its natural reading order, including right-to-left scripts.
SHAPED = {
    'ar': ('العربية', '阿拉伯语', 'أوتار', 'من', 'النجوم'),
    'fa': ('فارسی', '波斯语', 'تارهایی', 'از', 'ستاره‌ها'),
    'he': ('עברית', '希伯来语', 'מיתרים', '', 'מהכוכבים'),
    'ur': ('اردو', '乌尔都语', 'ستاروں', 'سے آئے', 'تار'),
    'ps': ('پښتو', '普什图语', 'له ستورو', 'راغلي', 'تارونه'),
    'ug': ('ئۇيغۇرچە', '维吾尔语', 'يۇلتۇزلاردىن', 'كەلگەن', 'تارلار'),
    'sd': ('سنڌي', '信德语', 'تارن', 'مان آيل', 'تارون'),
    'hi': ('हिन्दी', '印地语', 'सितारों', 'से आए', 'तार'),
    'bn': ('বাংলা', '孟加拉语', 'তারাদের', 'থেকে আসা', 'তার'),
    'as': ('অসমীয়া', '阿萨姆语', 'তৰাৰ', 'পৰা অহা', 'তাঁৰ'),
    'or': ('ଓଡ଼ିଆ', '奥迪亚语', 'ତାରାରୁ', 'ଆସିଥିବା', 'ତାର'),
    'ta': ('தமிழ்', '泰米尔语', 'விண்மீன்கள்', 'தந்த', 'தந்திகள்'),
    'te': ('తెలుగు', '泰卢固语', 'నక్షత్రాల', 'నుంచి వచ్చిన', 'తీగలు'),
    'ml': ('മലയാളം', '马拉雅拉姆语', 'നക്ഷത്രങ്ങളിൽ', 'നിന്നുള്ള', 'തന്ത്രികൾ'),
    'kn': ('ಕನ್ನಡ', '卡纳达语', 'ನಕ್ಷತ್ರಗಳಿಂದ', 'ಬಂದ', 'ತಂತಿಗಳು'),
    'mr': ('मराठी', '马拉地语', 'ताऱ्यांवरून', 'आलेल्या', 'तारा'),
    'pa': ('ਪੰਜਾਬੀ', '旁遮普语（古木基）', 'ਤਾਰਿਆਂ', 'ਤੋਂ ਆਈਆਂ', 'ਤਾਰਾਂ'),
    'gu': ('ગુજરાતી', '古吉拉特语', 'તારાઓથી', 'આવેલા', 'તાર'),
    'ne': ('नेपाली', '尼泊尔语', 'ताराहरूबाट', 'आएका', 'तार'),
    'si': ('සිංහල', '僧伽罗语', 'තරුවලින්', 'ආ', 'තත්'),
    'th': ('ไทย', '泰语', 'สายพิณ', 'จาก', 'ดวงดาว'),
    'lo': ('ລາວ', '老挝语', 'ສາຍພິນ', 'ຈາກ', 'ດວງດາວ'),
    'km': ('ខ្មែរ', '高棉语', 'ខ្សែពិណ', 'ពី', 'ដួងតារា'),
    'my': ('မြန်မာ', '缅甸语', 'ကြယ်များ', 'ဆီမှ', 'စောင်းကြိုးများ'),
    'hy': ('Հայերեն', '亚美尼亚语', 'Լարեր', '', 'աստղերից'),
    'ka': ('ქართული', '格鲁吉亚语', 'სიმები', '', 'ვარსკვლავებიდან'),
    'am': ('አማርኛ', '阿姆哈拉语', 'ከከዋክብት', 'የመጡ', 'አውታሮች'),
}
RTL = {'ar', 'fa', 'he', 'ur', 'ps', 'ug', 'sd'}


def full_title(key, parts):
    space = '' if key in {'lo', 'th', 'km', 'my'} else ' '
    return space.join(filter(None, parts)).replace('- ', '-')


EDITIONS = CORE | {k: (name, zh, full_title(k, words))
                   for k, (name, zh, *words) in (BLOCK | SHAPED).items()}


def svg_path(key):
    return (Path('.') if key in CORE else Path('languages')) / f'star-strings-{key}.svg'
