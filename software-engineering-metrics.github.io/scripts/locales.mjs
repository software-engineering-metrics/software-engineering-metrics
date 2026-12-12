// LOCALE_LABELS: the display name for every locale this book might ever
// serve, in that locale's own language (its endonym), from
// ../spec/locales-for-global-sharing-with-svelte/locales.tsv. This is a
// strict superset of the served locale codes below: an entry here for a
// locale not yet in SERVED_LOCALE_CODES just means the label is ready before
// the locale itself is translated and wired up. localeLabel() falls back to
// the raw code for anything not listed here, so a not-yet-labelled locale
// degrades to its code rather than throwing.
/** @type {Record<string, string>} */
export const LOCALE_LABELS = {
  'en-us': 'English (US)',
  'en-gb-oxendict': 'English (Great Britain, Oxford)',
  'en-gb': 'English (Great Britain)',
  'en-001': 'English (international)',
  'ar-001': 'العربية',
  'bn-001': 'বাংলা',
  'cy-001': 'Cymraeg',
  'cy-gb': 'Cymraeg (Prydain Fawr)',
  'da-001': 'Dansk',
  'de-001': 'Deutsch',
  'es-001': 'Español',
  'fr-001': 'Français',
  'hi-001': 'हिन्दी',
  'hi-in': 'हिन्दी (भारत)',
  'id-001': 'Bahasa Indonesia',
  'is-001': 'Íslenska',
  'is-is': 'Íslenska (Ísland)',
  'it-001': 'Italiano',
  'ja-001': '日本語',
  'ja-jp': '日本語 (日本)',
  'ko-001': '한국어',
  'ko-kr': '한국어 (대한민국)',
  'nl-001': 'Nederlands',
  'nl-nl': 'Nederlands (Nederland)',
  'pt-001': 'Português',
  'ru-001': 'Русский',
  'sv-001': 'Svenska',
  'sv-se': 'Svenska (Sverige)',
  'sw-001': 'Kiswahili',
  'sw-tz': 'Kiswahili (Tanzania)',
  'ur-001': 'اردو',
  'vi-001': 'Tiếng Việt',
  'vi-vn': 'Tiếng Việt (Việt Nam)',
  'zh-001': '中文',
  'zh-cn': '中文 (中国)',
  'it-it': 'Italiano (Italia)',
  'id-id': 'Bahasa Indonesia (Indonesia)',
  'tr-001': 'Türkçe',
  'tr-tr': 'Türkçe (Türkiye)',
  'th-001': 'ไทย',
  'th-th': 'ไทย (ประเทศไทย)',
  'zh-th': '中文 (泰国)',
  'hi-np': 'हिन्दी (नेपाल)',
  'cy-ar': 'Cymraeg (Ariannin)',
  'de-at': 'Deutsch (Österreich)',
  'bg-001': 'Български',
  'bg-bg': 'Български (България)',
  'cs-001': 'Čeština',
  'cs-cz': 'Čeština (Česko)',
  'pl-001': 'Polski',
  'pl-pl': 'Polski (Polska)',
  'ro-001': 'Română',
  'ro-ro': 'Română (România)',
  'uk-001': 'Українська',
  'he-001': 'עברית',
  'fr-be': 'Français (Belgique)',
  'fr-lu': 'Français (Luxembourg)',
  'nl-be': 'Nederlands (België)',
  'fi-001': 'Suomi',
  'fi-fi': 'Suomi (Suomi)',
  'hu-001': 'Magyar',
  'hu-hu': 'Magyar (Magyarország)',
  'da-dk': 'Dansk (Danmark)',
  'ur-pk': 'اردو (پاکستان)',
  'bho-in': 'भोजपुरी (भारत)',
  'bho-001': 'भोजपुरी',
  'el-gr': 'Ελληνικά (Ελλάδα)',
  'el-cy': 'Ελληνικά (Κύπρος)',
  'el-001': 'Ελληνικά',
  'et-ee': 'Eesti (Eesti)',
  'et-001': 'Eesti',
  'fa-ir': 'فارسی (ایران)',
  'fa-001': 'فارسی',
  'ga-ie': 'Gaeilge (Éire)',
  'ga-001': 'Gaeilge',
  'gu-in': 'ગુજરાતી (ભારત)',
  'gu-001': 'ગુજરાતી',
  'ha-ng': 'Hausa (Najeriya)',
  'ha-001': 'Hausa',
  'hr-hr': 'Hrvatski (Hrvatska)',
  'hr-001': 'Hrvatski',
  'jv-001': 'Basa Jawa',
  'kn-in': 'ಕನ್ನಡ (ಭಾರತ)',
  'kn-001': 'ಕನ್ನಡ',
  'lb-lu': 'Lëtzebuergesch (Lëtzebuerg)',
  'lb-001': 'Lëtzebuergesch',
  'lt-lt': 'Lietuvių (Lietuva)',
  'lt-001': 'Lietuvių',
  'lv-lv': 'Latviešu (Latvija)',
  'lv-001': 'Latviešu',
  'mr-in': 'मराठी (भारत)',
  'mr-001': 'मराठी',
  'mt-mt': 'Malti (Malta)',
  'mt-001': 'Malti',
  'pa-001': 'ਪੰਜਾਬੀ',
  'pcm-ng': 'Naijá (Nigeria)',
  'pcm-001': 'Naijá',
  'sk-sk': 'Slovenčina (Slovensko)',
  'sk-001': 'Slovenčina',
  'sl-si': 'Slovenščina (Slovenija)',
  'sl-001': 'Slovenščina',
  'ta-in': 'தமிழ் (இந்தியா)',
  'ta-001': 'தமிழ்',
  'te-in': 'తెలుగు (భారతదేశం)',
  'te-001': 'తెలుగు',
  'tl-ph': 'Tagalog (Pilipinas)',
  'tl-001': 'Tagalog',
  'wuu-cn': '吴语（中国）',
  'wuu-001': '吴语',
  'yue-hk': '粵語（香港）',
  'yue-001': '粵語'
};

/** @param {string} code */
export function localeLabel(code) {
  return LOCALE_LABELS[code] ?? code;
}

// The site's locale set, mirroring locales/*/ at the repository root
// (see ../spec/locales.md). Single source of truth for both the build
// scripts (sync-content.mjs, generate-manifest.mjs, the remark plugins) and
// the runtime UI ($lib/locales.js re-exports this). Every code here must
// have a locales/<code>/ directory with real content; the remaining planned
// locales in spec/locales.md's "Planned translated locales" are deliberately
// not here yet, since none has a locales/<code>/ directory on disk. ar-001, bn-001, cy-001,
// cy-gb, da-001, de-001, es-001, fr-001, hi-001, hi-in, id-001, is-001, it-001, ja-001, ja-jp, ko-001, ko-kr, nl-001, pt-001, ru-001, sv-001, sw-001, sw-tz, ur-001, vi-001, vi-vn, zh-001, zh-cn, tr-001, tr-tr, th-001, and th-th are genuinely translated locales (not English
// spelling variants) that ship only chapters/ so far, with no front-matter/,
// examples/, contributing/, or project/ section yet; the pages that read
// those sections degrade to an empty list or a chapter-page fallback rather
// than a broken link (see +page.svelte and contents/+page.svelte).
const SERVED_LOCALE_CODES = [
  'en-us',
  'en-gb-oxendict',
  'en-gb',
  'en-001',
  'ar-001',
  'bn-001',
  'cy-001',
  'cy-gb',
  'da-001',
  'de-001',
  'es-001',
  'fr-001',
  'hi-001',
  'hi-in',
  'id-001',
  'is-001',
  'is-is',
  'it-001',
  'ja-001',
  'ja-jp',
  'ko-001',
  'ko-kr',
  'nl-001',
  'nl-nl',
  'pt-001',
  'ru-001',
  'sv-001',
  'sv-se',
  'sw-001',
  'sw-tz',
  'ur-001',
  'vi-001',
  'vi-vn',
  'zh-001',
  'zh-cn',
  'it-it',
  'id-id',
  'tr-001',
  'tr-tr',
  'th-001',
  'th-th',
  'zh-th',
  'hi-np',
  'cy-ar',
  'de-at',
  'bg-001',
  'bg-bg',
  'cs-001',
  'cs-cz',
  'pl-001',
  'pl-pl',
  'ro-001',
  'ro-ro',
  'uk-001',
  'he-001',
  'fr-be',
  'fr-lu',
  'nl-be',
  'fi-001',
  'fi-fi',
  'hu-001',
  'hu-hu',
  'da-dk',
  'ur-pk',
  'bho-in',
  'bho-001',
  'el-gr',
  'el-cy',
  'el-001',
  'et-ee',
  'et-001',
  'fa-ir',
  'fa-001',
  'ga-ie',
  'ga-001',
  'gu-in',
  'gu-001',
  'ha-ng',
  'ha-001',
  'hr-hr',
  'hr-001',
  'jv-001',
  'kn-in',
  'kn-001',
  'lb-lu',
  'lb-001',
  'lt-lt',
  'lt-001',
  'lv-lv',
  'lv-001',
  'mr-in',
  'mr-001',
  'mt-mt',
  'mt-001',
  'pa-001',
  'pcm-ng',
  'pcm-001',
  'sk-sk',
  'sk-001',
  'sl-si',
  'sl-001',
  'ta-in',
  'ta-001',
  'te-in',
  'te-001',
  'tl-ph',
  'tl-001',
  'wuu-cn',
  'wuu-001',
  'yue-hk',
  'yue-001'
];

export const LOCALES = SERVED_LOCALE_CODES.map((code) => ({ code, label: localeLabel(code) }));

// Every locale, including en-us, is served under its own locale-prefixed
// path ("/en-us/chapters/x/", "/en-gb/chapters/x/", ...) via
// src/routes/[locale]/. DEFAULT_LOCALE is still meaningful as a fallback
// (getManifest(), sortedLocaleEntries()) and as this site's primary
// language for ordering, but it no longer gets special-cased unprefixed
// routing.
export const DEFAULT_LOCALE = 'en-us';

export const LOCALE_CODES = LOCALES.map((l) => l.code);

/** @param {string | undefined | null} locale */
export function isLocale(locale) {
  return !!locale && LOCALE_CODES.includes(locale);
}

/**
 * Sort locale codes the way a locale list should read (not currently used by
 * LocalePicker.svelte, whose dropdown keeps its own curated order; this is
 * ready for the "home page's locale list" feature described in
 * ../spec/locales-for-global-sharing-with-svelte/index.md, for once there is
 * more than one language to group): the default locale first, then grouped
 * by language name (the label text before any parenthetical), with each
 * group's `-001`/international variant before its regional siblings, then
 * groups and siblings alphabetically by label. Comparisons are plain
 * codepoint order (not `localeCompare()`), so the result is the same on
 * every machine and every Node/ICU version, not just "alphabetical in
 * whichever collation happens to be active."
 * @param {string[]} codes
 */
export function sortedLocaleEntries(codes) {
  /** @param {string} code */
  const languageName = (code) => localeLabel(code).split('(')[0].trim();
  /** @param {string} x @param {string} y */
  const byCodepoint = (x, y) => (x < y ? -1 : x > y ? 1 : 0);
  return [...codes].sort((a, b) => {
    if (a === DEFAULT_LOCALE || b === DEFAULT_LOCALE) {
      return a === b ? 0 : a === DEFAULT_LOCALE ? -1 : 1;
    }
    const languageOrder = byCodepoint(languageName(a), languageName(b));
    if (languageOrder !== 0) return languageOrder;
    const aIsWorld = a.endsWith('-001');
    const bIsWorld = b.endsWith('-001');
    if (aIsWorld !== bIsWorld) return aIsWorld ? -1 : 1;
    return byCodepoint(localeLabel(a), localeLabel(b));
  });
}

/** @param {string | undefined | null} locale */
export function localePrefix(locale) {
  return locale ? `/${locale}` : '';
}
