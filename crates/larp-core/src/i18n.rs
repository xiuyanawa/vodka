//! The display language of the panels drawn over the game: the F9 performance
//! overlay and the F10 settings menu.
//!
//! [`tr`] is the only entry point the drawing code needs. It returns the
//! Chinese display text when the language is Chinese and the text is known,
//! and the text itself otherwise, so an untranslated string stays readable
//! English rather than becoming a blank or a missing-glyph box.
//!
//! The language is `LARP_UI_LANGUAGE`, which the launcher sets from its own
//! language choice. It is read once: the panels are drawn every frame, and a
//! change of language takes effect at the next start, as the launcher's
//! language does.
//!
//! Nothing here is written to `settings.ini` or to the log: the keys and the
//! choice identifiers stay the canonical English ones.

use std::sync::OnceLock;

mod zh_cn;

/// The panel language, read once from `LARP_UI_LANGUAGE`; `en` when it is
/// unset or says anything else.
///
/// Only `zh-CN` is matched, exactly and without regard to case: the subset is
/// Simplified Chinese, so a Traditional Chinese launcher language falls back
/// to English rather than showing the wrong script. The launcher's other
/// languages are not errors either, so nothing is warned about.
pub fn language() -> &'static str {
    static LANGUAGE: OnceLock<&'static str> = OnceLock::new();
    LANGUAGE.get_or_init(|| {
        let said = std::env::var_os("LARP_UI_LANGUAGE")
            .map(|v| v.to_string_lossy().trim().to_ascii_lowercase());
        match said.as_deref() {
            Some("zh-cn") => "zh-CN",
            _ => "en",
        }
    })
}

/// Whether the panels are drawn in Simplified Chinese.
pub fn is_zh() -> bool {
    language() == "zh-CN"
}

/// `text` as the panels show it. A string with no translation is returned as it
/// is, in either language.
pub fn tr(text: &str) -> &str {
    if !is_zh() {
        return text;
    }
    zh_cn::lookup(text).unwrap_or(text)
}

/// `template` as the panels show it, with each `{name}` replaced by its value.
///
/// A translated template keeps the placeholder names of its English source, so
/// one call site serves both languages. `format!` cannot be used here: it needs
/// a literal, and the template is chosen at run time.
pub fn tr_with(template: &str, subs: &[(&str, &str)]) -> String {
    let mut out = tr(template).to_owned();
    for (name, value) in subs {
        out = out.replace(&format!("{{{name}}}"), value);
    }
    out
}

/// Whether `c` is drawn two grid columns wide: the CJK blocks, the fullwidth
/// forms and the CJK punctuation. Everything else takes one.
///
/// This is the layout's width rule, counted before anything is drawn, so it
/// covers a character the glyph subset may not have. The subset is generated
/// from the display table, and a test asserts the two agree.
pub fn is_wide(c: char) -> bool {
    let c = c as u32;
    (0x1100..=0x115F).contains(&c)
        || (0x2E80..=0xA4CF).contains(&c)
        || (0xA960..=0xA97F).contains(&c)
        || (0xAC00..=0xD7A3).contains(&c)
        || (0xF900..=0xFAFF).contains(&c)
        || (0xFE10..=0xFE19).contains(&c)
        || (0xFE30..=0xFE6F).contains(&c)
        || (0xFF00..=0xFF60).contains(&c)
        || (0xFFE0..=0xFFE6).contains(&c)
        || (0x20000..=0x3FFFD).contains(&c)
}

/// How many grid columns `c` takes.
pub fn char_cells(c: char) -> u32 {
    if is_wide(c) { 2 } else { 1 }
}

/// How many grid columns `text` takes when drawn. The panels' layout, wrapping
/// and truncation are counted in these, never in bytes or in characters.
pub fn display_width(text: &str) -> usize {
    text.chars().map(|c| char_cells(c) as usize).sum()
}

/// The whole display table, English source and Chinese text. The overlay's
/// glyph subset is generated from it, and a test there checks that every
/// character it uses has a glyph.
pub fn zh_table() -> &'static [(&'static str, &'static str)] {
    zh_cn::table()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn english_is_the_default_and_passes_text_through() {
        // The language is cached for the process, so this asserts the shape of
        // the fallback rather than a particular environment.
        assert!(matches!(language(), "en" | "zh-CN"));
        assert_eq!(tr("a string with no translation"), "a string with no translation");
    }

    #[test]
    fn substitution_replaces_every_named_placeholder() {
        let out = tr_with("This run: {value}.", &[("value", "720p")]);
        assert!(out.contains("720p"), "{out}");
        assert!(!out.contains("{value}"), "{out}");
    }

    #[test]
    fn substitution_leaves_an_unknown_name_alone() {
        let out = tr_with("File: {path}", &[("other", "x")]);
        assert!(out.contains("{path}"), "{out}");
    }

    #[test]
    fn width_counts_columns_not_bytes_or_characters() {
        assert_eq!(display_width("Resolution"), 10);
        assert_eq!(display_width("分辨率"), 6);
        assert_eq!(display_width("DLSS 锐化"), 4 + 1 + 4);
        // Fullwidth punctuation is two columns as well.
        assert_eq!(display_width("（），：；"), 10);
        assert_eq!(display_width(""), 0);
    }

    #[test]
    fn ascii_is_one_column_and_cjk_is_two() {
        for c in ['A', 'z', '0', ' ', '-', '.'] {
            assert_eq!(char_cells(c), 1, "{c:?}");
        }
        for c in ['分', '辨', '率', '（', '。'] {
            assert_eq!(char_cells(c), 2, "{c:?}");
        }
    }

    #[test]
    fn every_translated_string_is_non_empty_and_wide_aware() {
        for (en, zh) in zh_table() {
            assert!(!zh.is_empty(), "{en:?}");
            assert!(display_width(zh) > 0, "{en:?}");
        }
    }
}