//! The overlay's font: our own glyphs for the printable ASCII characters,
//! five pixels wide and nine high (seven above the baseline, two below
//! it), drawn here by hand. `#` is a pixel set; rows top to bottom, split
//! by `/`. [`glyph`] smooths them to ten by eighteen (Scale2x), which
//! rounds the diagonals.
//!
//! The Chinese glyphs are not hand drawn: [`cjk`] holds a 16 by 16 subset of
//! GNU Unifont, generated from the display table in `larp-core`. A Chinese
//! character takes two grid columns ([`cells`]) where an ASCII one takes one,
//! so the panel layout counts columns rather than characters.

/// Glyphs from 0x20 (space) to 0x7E (tilde).
const GLYPHS: [&str; 95] = [
    "...../...../...../...../...../...../...../...../.....", // space
    "..#../..#../..#../..#../..#../...../..#../...../.....", // !
    ".#.#./.#.#./...../...../...../...../...../...../.....", // "
    ".#.#./.#.#./#####/.#.#./#####/.#.#./.#.#./...../.....", // #
    "..#../.####/#.#../.###./..#.#/####./..#../...../.....", // $
    "##.../##..#/...#./..#../.#.../#..##/...##/...../.....", // %
    ".##../#..#./#.#../.#.../#.#.#/#..#./.##.#/...../.....", // &
    "..#../..#../...../...../...../...../...../...../.....", // '
    "...#./..#../.#.../.#.../.#.../..#../...#./...../.....", // (
    ".#.../..#../...#./...#./...#./..#../.#.../...../.....", // )
    "...../..#../#.#.#/.###./#.#.#/..#../...../...../.....", // *
    "...../..#../..#../#####/..#../..#../...../...../.....", // +
    "...../...../...../...../...../..#../..#../.#.../.....", // ,
    "...../...../...../#####/...../...../...../...../.....", // -
    "...../...../...../...../...../...../..#../...../.....", // .
    "...../....#/...#./..#../.#.../#..../...../...../.....", // /
    ".###./#...#/#..##/#.#.#/##..#/#...#/.###./...../.....", // 0
    "..#../.##../..#../..#../..#../..#../.###./...../.....", // 1
    ".###./#...#/....#/...#./..#../.#.../#####/...../.....", // 2
    "#####/...#./..#../...#./....#/#...#/.###./...../.....", // 3
    "...#./..##./.#.#./#..#./#####/...#./...#./...../.....", // 4
    "#####/#..../####./....#/....#/#...#/.###./...../.....", // 5
    "..##./.#.../#..../####./#...#/#...#/.###./...../.....", // 6
    "#####/....#/...#./..#../.#.../.#.../.#.../...../.....", // 7
    ".###./#...#/#...#/.###./#...#/#...#/.###./...../.....", // 8
    ".###./#...#/#...#/.####/....#/...#./.##../...../.....", // 9
    "...../...../..#../...../...../..#../...../...../.....", // :
    "...../...../..#../...../...../..#../.#.../...../.....", // ;
    "...#./..#../.#.../#..../.#.../..#../...#./...../.....", // <
    "...../...../#####/...../#####/...../...../...../.....", // =
    ".#.../..#../...#./....#/...#./..#../.#.../...../.....", // >
    ".###./#...#/....#/...#./..#../...../..#../...../.....", // ?
    ".###./#...#/....#/.##.#/#.#.#/#.#.#/.###./...../.....", // @
    ".###./#...#/#...#/#####/#...#/#...#/#...#/...../.....", // A
    "####./#...#/#...#/####./#...#/#...#/####./...../.....", // B
    ".###./#...#/#..../#..../#..../#...#/.###./...../.....", // C
    "###../#..#./#...#/#...#/#...#/#..#./###../...../.....", // D
    "#####/#..../#..../####./#..../#..../#####/...../.....", // E
    "#####/#..../#..../####./#..../#..../#..../...../.....", // F
    ".###./#...#/#..../#.###/#...#/#...#/.####/...../.....", // G
    "#...#/#...#/#...#/#####/#...#/#...#/#...#/...../.....", // H
    ".###./..#../..#../..#../..#../..#../.###./...../.....", // I
    "..###/...#./...#./...#./...#./#..#./.##../...../.....", // J
    "#...#/#..#./#.#../##.../#.#../#..#./#...#/...../.....", // K
    "#..../#..../#..../#..../#..../#..../#####/...../.....", // L
    "#...#/##.##/#.#.#/#.#.#/#...#/#...#/#...#/...../.....", // M
    "#...#/#...#/##..#/#.#.#/#..##/#...#/#...#/...../.....", // N
    ".###./#...#/#...#/#...#/#...#/#...#/.###./...../.....", // O
    "####./#...#/#...#/####./#..../#..../#..../...../.....", // P
    ".###./#...#/#...#/#...#/#.#.#/#..#./.##.#/...../.....", // Q
    "####./#...#/#...#/####./#.#../#..#./#...#/...../.....", // R
    ".####/#..../#..../.###./....#/....#/####./...../.....", // S
    "#####/..#../..#../..#../..#../..#../..#../...../.....", // T
    "#...#/#...#/#...#/#...#/#...#/#...#/.###./...../.....", // U
    "#...#/#...#/#...#/#...#/#...#/.#.#./..#../...../.....", // V
    "#...#/#...#/#...#/#.#.#/#.#.#/#.#.#/.#.#./...../.....", // W
    "#...#/#...#/.#.#./..#../.#.#./#...#/#...#/...../.....", // X
    "#...#/#...#/#...#/.#.#./..#../..#../..#../...../.....", // Y
    "#####/....#/...#./..#../.#.../#..../#####/...../.....", // Z
    ".###./.#.../.#.../.#.../.#.../.#.../.###./...../.....", // [
    "...../#..../.#.../..#../...#./....#/...../...../.....", // backslash
    ".###./...#./...#./...#./...#./...#./.###./...../.....", // ]
    "..#../.#.#./#...#/...../...../...../...../...../.....", // ^
    "...../...../...../...../...../...../#####/...../.....", // _
    ".#.../..#../...../...../...../...../...../...../.....", // `
    "...../...../.###./....#/.####/#...#/.####/...../.....", // a
    "#..../#..../#.##./##..#/#...#/#...#/####./...../.....", // b
    "...../...../.###./#..../#..../#...#/.###./...../.....", // c
    "....#/....#/.##.#/#..##/#...#/#...#/.####/...../.....", // d
    "...../...../.###./#...#/#####/#..../.###./...../.....", // e
    "..##./.#..#/.#.../###../.#.../.#.../.#.../...../.....", // f
    "...../...../.####/#...#/#...#/#...#/.####/....#/.###.", // g
    "#..../#..../#.##./##..#/#...#/#...#/#...#/...../.....", // h
    "..#../...../.##../..#../..#../..#../.###./...../.....", // i
    "...#./...../..##./...#./...#./...#./...#./#..#./.##..", // j
    "#..../#..../#..#./#.#../##.../#.#../#..#./...../.....", // k
    ".##../..#../..#../..#../..#../..#../.###./...../.....", // l
    "...../...../##.#./#.#.#/#.#.#/#.#.#/#.#.#/...../.....", // m
    "...../...../#.##./##..#/#...#/#...#/#...#/...../.....", // n
    "...../...../.###./#...#/#...#/#...#/.###./...../.....", // o
    "...../...../####./#...#/#...#/#...#/####./#..../#....", // p
    "...../...../.####/#...#/#...#/#...#/.####/....#/....#", // q
    "...../...../#.##./##..#/#..../#..../#..../...../.....", // r
    "...../...../.###./#..../.###./....#/####./...../.....", // s
    ".#.../.#.../###../.#.../.#.../.#..#/..##./...../.....", // t
    "...../...../#...#/#...#/#...#/#..##/.##.#/...../.....", // u
    "...../...../#...#/#...#/#...#/.#.#./..#../...../.....", // v
    "...../...../#...#/#...#/#.#.#/#.#.#/.#.#./...../.....", // w
    "...../...../#...#/.#.#./..#../.#.#./#...#/...../.....", // x
    "...../...../#...#/#...#/#...#/#...#/.####/....#/.###.", // y
    "...../...../#####/...#./..#../.#.../#####/...../.....", // z
    "...#./..#../..#../.#.../..#../..#../...#./...../.....", // {
    "..#../..#../..#../..#../..#../..#../..#../...../.....", // |
    ".#.../..#../..#../...#./..#../..#../.#.../...../.....", // }
    "...../...../.#.../#.#.#/...#./...../...../...../.....", // ~
];

/// A glyph's size before smoothing.
pub(crate) const WIDTH: usize = 5;
pub(crate) const HEIGHT: usize = 9;

/// The array every glyph is returned in: two cells wide and the smoothed
/// height. An ASCII glyph fills the left `2 * WIDTH` columns; a Chinese one
/// fills `CJK_SIZE` of them, so one drawing path serves both.
pub(crate) const ARRAY_W: usize = 4 * WIDTH;
pub(crate) const ARRAY_H: usize = 2 * HEIGHT;

/// A Chinese glyph's own size, and where it sits in the array: centred in the
/// two cells it occupies, on the same baseline as the ASCII glyphs.
const CJK_SIZE: usize = 16;
const CJK_LEFT: usize = 3;
const CJK_TOP: usize = 1;

mod cjk;

/// How many grid columns `c` takes: two for a Chinese glyph, one for anything
/// else. The panel's layout and truncation are counted in these.
pub(crate) fn cells(c: char) -> u32 {
    u32::from(cjk::rows(c).is_some()) + 1
}

/// How many columns of the glyph array the drawing must sample for `c`: the
/// right edge of its ink, since a Chinese glyph is inset in the array. The
/// drawing samples only these, so an ASCII glyph costs what it always did.
pub(crate) fn pixel_width(c: char) -> usize {
    if cjk::rows(c).is_some() {
        CJK_LEFT + CJK_SIZE
    } else {
        2 * WIDTH
    }
}

/// The glyph of `c` as rows of bits (bit 4 the left column), a box for
/// what the font does not have.
fn rows(c: char) -> [u8; HEIGHT] {
    let code = c as u32;
    if !(0x20..0x7F).contains(&code) {
        return [0x1F, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1F, 0, 0];
    }
    let mut out = [0u8; HEIGHT];
    for (row, text) in GLYPHS[(code - 0x20) as usize]
        .split('/')
        .enumerate()
        .take(HEIGHT)
    {
        out[row] = text
            .bytes()
            .fold(0, |bits, b| (bits << 1) | u8::from(b == b'#'));
    }
    out
}

/// The glyph of `c` in the shared array: an ASCII one smoothed to twice its
/// size (`2 * HEIGHT` rows of `2 * WIDTH` pixels), a Chinese one as its own
/// 16 by 16 bitmap. True where set.
pub(crate) fn glyph(c: char) -> [[bool; ARRAY_W]; ARRAY_H] {
    let mut out = [[false; ARRAY_W]; ARRAY_H];
    if let Some(cjk) = cjk::rows(c) {
        for (y, bits) in cjk.iter().enumerate() {
            for x in 0..CJK_SIZE {
                out[CJK_TOP + y][CJK_LEFT + x] = bits >> (CJK_SIZE - 1 - x) & 1 != 0;
            }
        }
        return out;
    }
    let rows = rows(c);
    let at = |x: isize, y: isize| {
        (0..WIDTH as isize).contains(&x)
            && (0..HEIGHT as isize).contains(&y)
            && rows[y as usize] >> (WIDTH as isize - 1 - x) & 1 != 0
    };
    for y in 0..HEIGHT as isize {
        for x in 0..WIDTH as isize {
            // Scale2x: each pixel becomes four, a corner taking the colour
            // of the two neighbours beside it when those agree and the two
            // across disagree.
            let p = at(x, y);
            let (up, left, right, down) = (at(x, y - 1), at(x - 1, y), at(x + 1, y), at(x, y + 1));
            let e0 = if left == up && left != down && up != right {
                up
            } else {
                p
            };
            let e1 = if up == right && up != left && right != down {
                right
            } else {
                p
            };
            let e2 = if down == left && down != right && left != up {
                left
            } else {
                p
            };
            let e3 = if right == down && right != up && down != left {
                down
            } else {
                p
            };
            let (ox, oy) = (2 * x as usize, 2 * y as usize);
            out[oy][ox] = e0;
            out[oy][ox + 1] = e1;
            out[oy + 1][ox] = e2;
            out[oy + 1][ox + 1] = e3;
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn ascii_keeps_one_cell_and_its_own_width() {
        for c in ['A', 'z', '0', ' ', '~'] {
            assert_eq!(cells(c), 1, "{c:?}");
            assert_eq!(pixel_width(c), 2 * WIDTH, "{c:?}");
        }
    }

    #[test]
    fn chinese_takes_two_cells() {
        assert_eq!(cells('分'), 2);
        assert_eq!(pixel_width('分'), CJK_LEFT + CJK_SIZE);
    }

    #[test]
    fn an_unknown_character_is_a_one_cell_box() {
        // Not in the subset: still a box, still one cell, never a panic.
        assert_eq!(cells('㐀'), 1);
        let g = glyph('㐀');
        assert!(g.iter().any(|r| r.iter().any(|&b| b)));
    }

    #[test]
    fn ascii_glyphs_stay_inside_their_own_columns() {
        let g = glyph('A');
        for row in g {
            assert!(row[2 * WIDTH..].iter().all(|&b| !b), "ASCII ink past its cell");
        }
    }

    #[test]
    fn chinese_glyphs_stay_inside_the_array() {
        let g = glyph('分');
        assert!(g.iter().any(|r| r.iter().any(|&b| b)));
        for row in g {
            assert!(row[CJK_LEFT + CJK_SIZE..].iter().all(|&b| !b));
        }
    }

    #[test]
    fn every_translated_character_has_a_glyph() {
        // The subset is generated from the display table. A character added to
        // a translation without regenerating the subset would draw as a box,
        // so this is the check that catches it.
        let mut missing = String::new();
        for (_, zh) in larp_core::i18n::zh_table() {
            for c in zh.chars() {
                if larp_core::i18n::is_wide(c) && cjk::rows(c).is_none() && !missing.contains(c) {
                    missing.push(c);
                }
            }
        }
        assert!(missing.is_empty(), "no glyph for: {missing}");
    }

    #[test]
    fn the_width_rule_and_the_subset_agree() {
        for (_, zh) in larp_core::i18n::zh_table() {
            for c in zh.chars() {
                let laid_out = larp_core::i18n::char_cells(c);
                let drawn = cells(c);
                assert_eq!(laid_out, drawn, "{c:?} is laid out as {laid_out} but drawn as {drawn}");
            }
        }
    }
}
