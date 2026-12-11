# नेविगेशन: बनावल फाइल कइसे काम करेली

हर लोकेल खातिर चार नेविगेशन चीज ओह लोकेल के विषय से बनेली, हाथ से ना लिखल जाली (साथे `README.md`, संदर्भ लोकेल `en-gb-oxendict` खातिर एक बेर बनल):

- `README.md` (भंडार के घर पन्ना पर विषय-सूची; खाली संदर्भ लोकेल)
- `locales/<locale>/index.md` (छपल साइट के घर पन्ना)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (लिंक वाली विषय अनुक्रमणिका)

इनका के [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py) बनावेला। इनका के हाथ से मत संपादित करीं, काहे कि अगिला बनावट रउआ बदलाव के ऊपर लिख दी।

## कब दोबारा बनावल जाव

जब रउआ ई करीं त `just nav` (भा `python3 tools/gen_nav.py`) चलाईं:

- विषय जोड़ीं, हटाईं, नाँव भा संख्या बदलीं, भा
- विषय के `# N.M Title` शीर्षक बदलीं (विषय-सूची एकरा के लेले)।

`locales/en-gb-oxendict/` के नीचे कुछ बदलनी त पहिले `python3 tools/localize.py` चलाईं, जेहसे `gen_nav.py` के पढ़े से पहिले बाकी तीन लोकेल के विषय (आ ओकर बनल शीर्षक) अद्यतन रहें; [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md) देखीं।

## ई कइसे काम करेला

हर लोकेल खातिर `gen_nav.py` हर `locales/<locale>/topics/*.md` फाइल पढ़ेला, दशमलव संख्या से क्रम लगावेला, भाग से समूह बनावेला, आ:

- हर विषय के H1 शीर्षक से भाग-दर-भाग विषय-सूची बनावेला,
- ओकरा के `locales/<locale>/index.md` आ `locales/<locale>/front-matter/table-of-contents.md` में लिखेला (आ खाली संदर्भ लोकेल खातिर `README.md` में),
- मूल शब्द के तय सूची खातिर मुख्य विषय (भाग 1 से 8) खंगालेला आ विषय अनुक्रमणिका `locales/<locale>/topics/09-07-index.md` में लिखेला।

साझा तय पाठ (परिचय अनुच्छेद, "How to read this book", "Cross-cutting themes" आ भाग शीर्षक) विषय गद्य जइसहीं `tools/localize.py` के लोकेल फंक्शन से स्थानीय बनेला, एहसे बनल पन्ना हर लोकेल में स्वाभाविक पढ़ाला।

भाग शीर्षक स्क्रिप्ट के ऊपर के नजदीक `PART_TITLES` शब्दकोश में रहेलें। जनरेटर कोलन-शैली भाग शीर्षक ("Part 2: Delivery and Flow Metrics") लेला, कबो em-dash ना।

## ई का ना छूवेला

भंडार के जड़ के विनिर्देश (`spec/index.md`, `spec/structure.md` आ ओकर साथी) हाथ से लिखल सच के स्रोत ह। जनरेटर ओकरा के ना लिखेला, आ ऊ छपल साइट के हिस्सा ना ह। ढाँचा बदलीं त खुद `spec/structure.md` अद्यतन करीं, फेर बनल फाइल खातिर `just nav` आ सब कुछ मिलत बा पक्का करे खातिर `just test` चलाईं।
