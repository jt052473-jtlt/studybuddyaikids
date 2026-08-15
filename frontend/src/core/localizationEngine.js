/**
 * Localization Engine
 * Manages translation dictionaries and directionality (LTR / RTL).
 */
export class LocalizationEngine extends EventTarget {
  constructor() {
    super();
    this.currentLang = 'en';
    this.translations = {};
    this.dir = 'ltr';
  }

  loadLanguageData(langData) {
    if (langData) {
      this.currentLang = langData.lang || 'en';
      this.translations = langData.translations || {};
      this.dir = langData.dir || 'ltr';

      document.documentElement.setAttribute('dir', this.dir);
      document.documentElement.setAttribute('lang', this.currentLang);

      this.dispatchEvent(new CustomEvent('languagechange', {
        detail: { lang: this.currentLang, dir: this.dir }
      }));
    }
  }

  t(key, params = {}, fallback = '') {
    let text = this.translations[key] || (typeof fallback === 'string' ? fallback : '') || key;
    if (typeof params === 'object' && params !== null) {
      for (const [k, v] of Object.entries(params)) {
        text = text.replace(new RegExp(`{${k}}`, 'g'), v);
      }
    }
    return text;
  }
}

export const localizationEngine = new LocalizationEngine();

export async function loadLanguage(lang) {
  try {
    const res = await fetch(`/data/localization/${lang}.json`);
    const json = await res.json();
    localizationEngine.loadLanguageData(json);
  } catch (err) {
    localizationEngine.loadLanguageData({ lang, dir: lang === 'ar' ? 'rtl' : 'ltr', translations: {} });
  }
}

export function t(key, params = {}, fallback = '') {
  return localizationEngine.t(key, params, fallback);
}
