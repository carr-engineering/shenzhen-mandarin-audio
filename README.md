<h1 align="center">Shenzhen Chinese Audio</h1>
<p align="center"><b>Mandarin and Cantonese pronunciation audio: two Mandarin syllable voices, 6,700+ Mandarin words, and 5,358 Cantonese syllable recordings.</b></p>

<div align="center">

| | Opus (bitrate shown per set) | AAC 48k | Opus 24k, silence trimmed | Opus 16k, silence trimmed |
| --- | --- | --- | --- | --- |
| Mandarin syllables — voice 1 | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-syllables-voice1-opus-48k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-syllables-voice1-aac-48k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-syllables-voice1-opus-24k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-syllables-voice1-opus-16k.zip) |
| Mandarin syllables — voice 2 | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-syllables-voice2-opus-48k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-syllables-voice2-aac-48k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-syllables-voice2-opus-24k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-syllables-voice2-opus-16k.zip) |
| Mandarin words (2+ syllables) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-words-opus-48k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-words-aac-48k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-words-opus-24k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/mandarin-words-opus-16k.zip) |
| Cantonese syllables — voice 1 | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/cantonese-syllables-voice1-opus-24k.zip) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/cantonese-syllables-voice1-aac-48k.zip) | (already 24 kbps) | [![Download](https://img.shields.io/badge/⬇-download-2ea44f?style=for-the-badge)](https://github.com/carr-engineering/shenzhen-mandarin-audio/releases/latest/download/cantonese-syllables-voice1-opus-16k.zip) |

<sub>Rebuilt automatically when dataset or release-workflow files change on <code>main</code> · <a href="https://github.com/carr-engineering/shenzhen-mandarin-audio/releases">all releases</a> · <a href="https://github.com/carr-engineering/shenzhen-mandarin-audio">source</a></sub>

</div>

<p align="center">Audio sourced from <a href="https://data.gov.tw/dataset/5961">data.gov.tw</a>, <a href="https://github.com/hugolpz/audio-cmn">hugolpz/audio-cmn</a>, and <a href="https://github.com/jyutnet/jyutnet-cantonese-syllables">粵音資料集叢 (Jyut.net)</a>. Available in compact, mobile-friendly formats.</p>
<p align="center">Not affiliated with the source projects. See the licensing notes in each section below.</p>

## Compact sets

`mandarin_syllables_voice1_opus_24k`, `mandarin_syllables_voice2_opus_24k` and
`mandarin_words_opus_24k` are derived from the 48 kbps Opus sets by
[`scripts/encode_compact.py`](scripts/encode_compact.py): libopus at 24 kbps in speech (`voip`)
mode, with leading and trailing silence trimmed (50 ms kept before the first and 100 ms after the
last sound above -50 dBFS). The `_opus_16k` folders are made the same way at 16 kbps. Both are
meant for apps that install the audio:

| Set | Opus 48k | Opus 24k, silence trimmed | Opus 16k, silence trimmed |
| --- | --- | --- | --- |
| Mandarin syllables — voice 1 | 8.6 MiB | 4.5 MiB | 3.1 MiB |
| Mandarin syllables — voice 2 | 8.4 MiB | 4.2 MiB | 2.9 MiB |
| Mandarin words | 51.5 MiB | 24.2 MiB | 16.8 MiB |
| Cantonese syllables — voice 1 | – | 18.3 MiB (original, not trimmed) | 12.5 MiB (not trimmed) |

`cantonese_syllables_voice1_opus_16k` is re-encoded from the original 24 kbps files, the best copy there is.

They are a second lossy generation of the 48 kbps files (the original MP3/WAV sources are not
kept here), so prefer the 48 kbps sets where size does not matter. Rerun the script after a 48 kbps
file changes; it re-encodes only what is missing or older than its source.

## File organization and migration

Audio folders are flat: use a numbered pronunciation directly as the filename.
Mandarin uses Hanyu Pinyin (`ma1.opus`); Cantonese uses Jyutping (`gaa3.opus`).
Multi-syllable Mandarin word filenames join syllables with underscores
(`peng2_you5.m4a`). No lookup manifest is required.


## Quick listen

### Mandarin syllables

| | Tone 1 | Tone 2 | Tone 3 | Tone 4 | Tone 5 (neutral) |
| --- | --- | --- | --- | --- | --- |
| **ma** | mā<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ma1.m4a) | má<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ma2.m4a) | mǎ<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ma3.m4a) | mà<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ma4.m4a) | ma<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ma5.m4a) |
| **ba** | bā<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ba1.m4a) | bá<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ba2.m4a) | bǎ<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ba3.m4a) | bà<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ba4.m4a) | ba<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/ba5.m4a) |
| **shi** | shī<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/shi1.m4a) | shí<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/shi2.m4a) | shǐ<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/shi3.m4a) | shì<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/shi4.m4a) | shi<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/shi5.m4a) |
| **li** | lī<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/li1.m4a) | lí<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/li2.m4a) | lǐ<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/li3.m4a) | lì<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/li4.m4a) | li<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/li5.m4a) |
| **zi** | zī<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/zi1.m4a) | zí<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/zi2.m4a) | zǐ<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/zi3.m4a) | zì<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/zi4.m4a) | zi<br>[▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_syllables_voice1_aac_48k/zi5.m4a) |

### Mandarin words

| Word | Pinyin | Meaning | Audio |
| --- | --- | --- | --- |
| 朋友 | péng you | friend | [▶ play](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_words_aac_48k/peng2_you5.m4a) |
| 谢谢 | xiè xie | thank you | [▶ play](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_words_aac_48k/xie4_xie5.m4a) |
| 高兴 | gāo xìng | happy | [▶ play](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_words_aac_48k/gao1_xing4.m4a) |
| 半途而废 | bàn tú ér fèi | to give up halfway | [▶ play](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_words_aac_48k/ban4_tu2_er2_fei4.m4a) |
| 画蛇添足 | huà shé tiān zú | lit. to draw legs on a snake; fig. to ruin something by adding superfluous detail | [▶ play](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/mandarin_words_aac_48k/hua4_she2_tian1_zu2.m4a) |

## Mandarin syllable pronunciation

Per-syllable audio for two speakers, covering the full set of Mandarin
syllable–tone combinations. Per-voice totals (1467 files each):

| Set | Voice 1 (female) | Voice 2 (male) | Combined |
| --- | --- | --- | --- |
| Original (MP3/WAV) | 32.0 MiB | 33.2 MiB | 65.2 MiB |
| **Opus 48k (libopus)** | 8.6 MiB | 8.4 MiB | **17.0 MiB** |
| **AAC 48k (AAC-LC)** | 10.2 MiB | 9.8 MiB | **20.0 MiB** |

### Source & licensing

- **Source:** Taiwan government open-data platform, dataset 5961 —
  <https://data.gov.tw/dataset/5961>
- **License:** Open Government Data License, version 1.0, which is compatible with CC BY 4.0.
  See <https://data.gov.tw/license>.
- **Attribution:** Please retain attribution to the original data provider on
  data.gov.tw when redistributing. Verify the exact attribution string and any
  updated terms on the dataset page before shipping.


#### 1. Format conversion

All clips were re-encoded to two compact, mobile-friendly formats, both at
48 kbps, mono, 24 kHz.

#### 2. Tone-1 filename normalization

In the source, **tone 1 is unmarked** (e.g. `F_a.mp3`, `F_ai.mp3`), while tones
2–5 carry an explicit digit (`F_a2`, `F_a4`, `F_a5`). For consistency, every
tone-1 file now carries an explicit **`1`**: `F_ai.mp3  ->  ai1.opus / ai1.m4a`

#### 3. `ch5` → `q5` correction

The voice-1 set originally contained a syllable `ch5` where the
voice-2 set had `q5`. Since the attached bopomofo list contains a
listing for `q5` and not for `ch5`, the voice-1 file was corrected to `q5`.

## Cantonese syllable pronunciation

**5,358 Jyutping syllable–tone recordings**, one native Hong Kong male speaker
(upstream speaker ID `kt`, voice 1 here), from **粵音資料集叢 (Jyut.net)**.


### Source, licensing and processing

- **Source:** [jyutnet/jyutnet-cantonese-syllables](https://github.com/jyutnet/jyutnet-cantonese-syllables),
  pinned revision [`4f4204b03a`](https://github.com/jyutnet/jyutnet-cantonese-syllables/tree/4f4204b03a3694cb4451ffeda064bc1e6c71629f).
- **Attribution:** **粵音資料集叢**.
- **License:** [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/).
- **Opus:** original mono, 24 kbps Ogg Opus files copied **byte-for-byte**.
  Only the directory hierarchy was flattened; Jyutping basenames are unchanged.
- **AAC:** converted from the original Opus to AAC-LC at **48 kbps, mono,
  24 kHz**, matching the Mandarin AAC settings.

| Edition | Flat filename example | Audio files | Audio size |
| --- | --- | ---: | ---: |
| Original Opus 24k | `cantonese_syllables_voice1_opus_24k/gaa3.opus` | 5,358 | 19,218,618 bytes (18.33 MiB) |
| Opus 16k | `cantonese_syllables_voice1_opus_16k/gaa3.opus` | 5,358 | 13,093,307 bytes (12.49 MiB) |
| AAC 48k | `cantonese_syllables_voice1_aac_48k/gaa3.m4a` | 5,358 | 45,852,769 bytes (43.73 MiB) |

Sizes sum the audio files only, excluding license files, filesystem overhead,
ZIP compression and Git history. All editions use the same set of filenames.
Use the numbered Jyutping directly; there is **no manifest**, spelling-alias
layer, synthesized word set, or fallback audio from another dataset.

### Quick listen

| Jyutping | Opus 24k | AAC 48k |
| --- | --- | --- |
| `maa1` | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_opus_24k/maa1.opus) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_aac_48k/maa1.m4a) |
| `maa2` | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_opus_24k/maa2.opus) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_aac_48k/maa2.m4a) |
| `maa3` | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_opus_24k/maa3.opus) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_aac_48k/maa3.m4a) |
| `maa4` | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_opus_24k/maa4.opus) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_aac_48k/maa4.m4a) |
| `maa5` | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_opus_24k/maa5.opus) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_aac_48k/maa5.m4a) |
| `maa6` | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_opus_24k/maa6.opus) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_aac_48k/maa6.m4a) |
| `gaa3` (咖 in 咖啡) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_opus_24k/gaa3.opus) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_aac_48k/gaa3.m4a) |
| `fe1` (啡 in 咖啡) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_opus_24k/fe1.opus) | [▶](https://cdn.jsdelivr.net/gh/carr-engineering/shenzhen-mandarin-audio@main/cantonese_syllables_voice1_aac_48k/fe1.m4a) |

### Dictionary coverage and known gaps

The **14 October 2026 audit** compared this pinned inventory with
`cccanto-webdist.txt`, CC-Canto version **2017-02-02**, not the separate
CC-CEDICT Cantonese-reading supplement or an arbitrary merged dictionary.
Of 34,335 entries, **34,283 (99.85%)** had fully resolved readings and audio
coverage before corrections. There were 2,201 distinct numbered syllables,
of which 2,175 had audio; 28 entries used missing syllables, and another
24 had unresolved reading notation.


#### Likely dictionary spelling inconsistencies

| Dictionary syllable | Affected word and original reading | Suggested reading | Confidence / reference |
| --- | --- | --- | --- |
| `la1` | 啦 `la1` | `laa1` | High for vowel spelling; check intended particle sense. [Words.hk](https://words.hk/zidin/啦) |
| `wa2` | 𢱑子 `wa2 zi2` | `waa2 zi2` | High. [LSHK table](https://github.com/lshk-org/jyutping-table) |
| `seo4` | 瀡滑梯 `seo4 waat6 tai1` | `soe4 waat6 tai1` | High; transposed vowel spelling. [Words.hk](https://words.hk/zidin/瀡) |
| `seo6` | 叨叨絮絮 `dou1 dou1 seo6 seoi6` | `dou1 dou1 seoi6 seoi6` | High for spelling; preferred tonal variant of the expression merits review. [Jyut.net](https://jyut.net/query?q=絮) |
| `yat6` | 成日 `seng4 yat6` | `seng4 jat6` | High; Jyutping uses `j`. [LSHK table](https://github.com/lshk-org/jyutping-table) |
| `ye5` | 演野 `jin2 ye5` | `jin2 je5` | High. [CantoDict](https://www.cantonese.sheik.co.uk/dictionary/characters/1085/?full=true) |
| `yuk1` | 郁郁 `yuk1 yuk1` | `juk1 juk1` | High. [LSHK table](https://github.com/lshk-org/jyutping-table) |

All suggested replacement syllables have audio, but original dictionary
spellings remain unavailable when looked up literally.

#### Readings requiring an editorial decision

| Reading | Affected entry | Issue / candidates; no replacement applied |
| --- | --- | --- |
| `la5` | 啦, two entries | Vowel likely `laa`; intended particle tone unresolved. `laa1` and `laa5` files exist. |
| `om1` | 媕 | References disagree between `om1` and `am1`. |
| `moi4` | 氂 / 牦 | Some references list `moi4`; others support `mou4` or `lei4`. Review the intended sense. |

#### Five attested syllables without recordings in this dataset

| Missing syllable | Affected dictionary entries | Meaning |
| --- | --- | --- |
| `pet1` | 籮噼 / 籮Ｐｅｔ `lo1 pet1` | Buttocks |
| `pet6` | 一坺 `jat1 pet6`; 濕坺坺 `sap1 pet6 pet6` | Lump of sticky material; wet/damp |
| `nget6` | 老齧齧 / 老嚙嚙 `lou5 nget6 nget6` | Very old; tough/over-mature food |
| `bet6` | 淋ｂａｔｂａｔ `nam4 bet6 bet6` | Soft and mushy; meek |
| `tet6` | 扁ｐａｔｐａｔ `bin2 tet6 tet6` | Very flat |

#### Other literal gaps and unresolved notation

The audit also found English loanword/letter-name spellings `ben1`, `es1`,
`jon1`, `plen1`, `pot1`, `wen1`, `p5`, `w5`, `r5`, `wet1`, and `yo1` in
嗨喲 (“hey yo”). These are excluded from additional-recording priorities,
but remain literal lookup gaps.

The following **24 entries** contain unresolved notation (missing tone numbers,
English fragments, or unromanized characters). They are documented unchanged:

| Entry | Original reading | Unresolved token(s) |
| --- | --- | --- |
| 三Ｔ | `saam1 Ｔ` | `t` |
| 二奶仔 | `ji6 naai zai2` | `naai` |
| 去ｗｅｔ | `heoi3 ｗｅｔ` | `wet` |
| 啱ｆｅｅｌ | `ngaam1ｆｅｅｌ` | `feel` |
| 多啦Ａ夢 | `do1 laa1 Ａ mung6` | `a` |
| 揸ｆｉｔ人 | `zaa1 ｆｉｔ jan4` | `fit` |
| 揸ｆｉｔ | `zaa1ｆｉｔ` | `fit` |
| 散ｂａｎｄ | `saan3ｂａｎｄ` | `band` |
| 民族ＬＯＯＫ | `man4 zuk6ＬＯＯＫ` | `look` |
| 貨Ｖａｎ | `fo3 Ｖａｎ` | `van` |
| 阿ｓｉｒ | `aa3ｓｉｒ` | `sir` |
| Ｈ５Ｎ１禽流感 | `Ｈ ng5 en1 jat1 kam4 lau4 gam2` | `h` |
| Ｓｅｔ頭 | `set tau4` | `set` |
| 一筆ＯＵＴ銷 | `jat1 bat1ＯＵＴ siu1` | `out` |
| 揸ｌｉｆｔ人 | `zaa1ｌｉｆｔ jan4` | `lift` |
| 訂親 | `ding can1` | `ding` |
| 諗埋一面 | `nam maai4 jat1 min6` | `nam` |
| 𧨾 | `tam` | `tam` |
| 乞 | `hat` | `hat` |
| 囪 | `tung` | `tung` |
| 戸 | `戸` | `戸` |
| 抦 | `beng` | `beng` |
| 榲 | `榲` | `榲` |
| 筓 | `筓` | `筓` |

### Reproducing the import

With Python 3, `ffmpeg` and `ffprobe` installed:

```sh
python3 scripts/import_jyutnet.py
# Recheck originals, encodings and durations without regenerating audio:
python3 scripts/import_jyutnet.py --verify-only
```

The importer verifies the pinned upstream Git blob hashes, rejects filename
collisions, and decodes every file. It stores no runtime manifest or dictionary
correction data. Release ZIPs contain the flat audio folder plus its attribution
and license files.

## Mandarin word pronunciation

Whole-word audio for Mandarin words of **two or more syllables**, keyed by
Hanyu Pinyin. Complements the syllable set above — single-character words are
intentionally left to syllable-audio playback instead of duplicated here.

### Source & licensing

- **Source:** [`hugolpz/audio-cmn`](https://github.com/hugolpz/audio-cmn),
  `96k/hsk` tier, pinned commit
  [`ff9ed3d0c6`](https://github.com/hugolpz/audio-cmn/tree/ff9ed3d0c631195bd2c06f39450f3264c7124040).
- **License: CC BY-SA** (share-alike) — a **different license** than the
  syllable set above. Word recordings by Yue Tan (Shtooka `cmn-caen-tan`),
  curated by Hugo Lopez.
- **Attribution:** credit `hugolpz/audio-cmn`, Yue Tan, and Hugo Lopez when
  redistributing. Because CC BY-SA is share-alike, any redistribution of this
  word-audio subset must remain under CC BY-SA (or a compatible license).

The original download is keyed by **hanzi** (e.g. `cmn-一下.mp3`), which
doesn't identify a pronunciation on its own — the same hanzi can have more
than one valid reading. And, keying by hanzi hinders that other words with
the same pronunciation (homophones) reuse the audio files.

### Processing applied

#### 1. Hanzi → Pinyin mapping via CC-CEDICT

Each hanzi filename was mapped to its Hanyu Pinyin reading using CC-CEDICT.

#### 2. Filtering

Starting from 8,569 hanzi recordings in `96k/hsk`, the following were
excluded:

| Excluded category | Count |
| --- | --- |
| Single-character words (covered by syllable audio instead) | 1,400 |
| Hanzi with no CC-CEDICT match | 7 |
| Grammar-pattern / reduplication example clips (e.g. `一_也_.mp3`, `一会儿_一会儿_.mp3` — not standalone dictionary words) | 27 |
| **Remaining (2+ syllable, CC-CEDICT-matched) words** | **6,726** |

#### 3. Pinyin ambiguity resolution

70 of the 6,726 words have a hanzi with **more than one possible pinyin
reading** in CC-CEDICT (e.g. 上头 could be `shang4 tou2` or `shang4 tou5`,
with different meanings). Each was resolved by listening to the recording —
see [Pinyin disambiguation](#pinyin-disambiguation) below for the full list
of candidates and what was chosen.

A separate, smaller effect: 98 pairs of genuinely different words share
identical pinyin (e.g. 工夫/功夫, both `gong1 fu5`) — only one audio file can
occupy that filename, so one word's recording is used and the other's is
dropped. This is a homophone collision, not a pinyin-ambiguity call, and
isn't part of the table below.

#### 4. Format conversion

Same settings as the syllable set: re-encoded to Opus and AAC, both at
**48 kbps, mono, 24 kHz**.

### Size comparison

| Set | Size |
| --- | --- |
| Original (MP3, 96k tier) | 107.8 MiB |
| **Opus 48k** | **51.5 MiB** |
| **AAC 48k** | **59.9 MiB** |

### Pinyin disambiguation

For the 70 words where a hanzi has multiple valid CC-CEDICT pinyin readings,
here is what the candidates were and which reading was chosen for the audio
filename (marked **✓**).

> **A note on this table:** "I
> went through each of these by listening to the recording and matching it
> against the candidate readings as best as I could. But, since I'm
> not a native speaker, there are certainly mistakes in here. Where none of
> the candidates were an HSK-level word, I gave priority to the more common
> reading between the options.
> Distinguishing neutral tone (5) from tones 2/4 by ear was often hard,
> so those calls are the ones most likely to be wrong."

<details>
<summary>70 disambiguated words (click to expand)</summary>

| Word | Candidate readings | Chosen |
| --- | --- | --- |
| 一哄而散 | `yi1 hong1 er2 san4` **✓** — to disperse in confusion (idiom)<br>`yi1 hong4 er2 san4` — see 一哄而散[yi1 hong1 er2 san4] | `yi1 hong1 er2 san4` |
| 上头 | `shang4 tou2` — (of alcohol, love etc) to go to one's head; (of an idea, a song etc) to get into one's head; to capture one's…<br>`shang4 tou5` **✓** — the authorities; those in charge; the higher-ups; the top; the upper part; (its) surface | `shang4 tou5` |
| 不是 | `bu4 shi4` **✓** — is not; no<br>`bu4 shi5` — fault; blame | `bu4 shi4` |
| 东西 | `dong1 xi1` — east and west<br>`dong1 xi5` **✓** — CL:個\|个[ge4],件[jian4]; person | `dong1 xi5` |
| 买卖 | `mai3 mai4` **✓** — to buy and sell<br>`mai3 mai5` — purchase and sale; transaction; shop; store | `mai3 mai4` |
| 人家 | `ren2 jia1` **✓** — CL:戶\|户[hu4],家[jia1]; dwelling<br>`ren2 jia5` — I, me (referring to oneself as "one" or "people"); he, she or they | `ren2 jia1` |
| 便宜 | `bian4 yi2` — convenient<br>`pian2 yi5` **✓** — a petty advantage; cheap; inexpensive | `pian2 yi5` |
| 公道 | `gong1 dao4` **✓** — fairness; justice<br>`gong1 dao5` — equitable; fair | `gong1 dao4` |
| 出息 | `chu1 xi1` — to exhale (Buddhism); to yield interest, profit etc<br>`chu1 xi5` **✓** — future prospects; profit | `chu1 xi5` |
| 出来 | `chu1 lai2` **✓** — to appear; to arise<br>`chu5 lai5` — (after a verb, indicates coming out, completion of an action, or ability to discern or detect) | `chu1 lai2` |
| 分子 | `fen1 zi3` **✓** — (chemistry) molecule; (math.) numerator of a fraction<br>`fen4 zi3` — member of a class or group; people of a certain type; variant of 分子[fen4 zi3]<br>`fen4 zi5` — Taiwan variant of 份子[fen4 zi5] | `fen1 zi3` |
| 分量 | `fen1 liang4` — (vector) component<br>`fen4 liang4` **✓** — (food) portion size<br>`fen4 liang5` — (fig.) weight (importance, prestige, authority etc); (of written material) density; quantity; weight; measure | `fen4 liang4` |
| 同行 | `tong2 hang2` **✓** — of the same trade, occupation or industry; person of the same profession<br>`tong2 xing2` — to journey together | `tong2 hang2` |
| 告诉 | `gao4 su4` — to press charges; to file a complaint<br>`gao4 su5` **✓** — to tell; to inform; to let know | `gao4 su5` |
| 土地 | `tu3 di4` **✓** — CL:片[pian4],塊\|块[kuai4]; land<br>`tu3 di5` — genius loci; local god | `tu3 di4` |
| 地方 | `di4 fang1` — local; region<br>`di4 fang5` **✓** — CL:處\|处[chu4]; aspect; part | `di4 fang5` |
| 地道 | `di4 dao4` **✓** — causeway; tunnel<br>`di4 dao5` — authentic; genuine | `di4 dao4` |
| 多少 | `duo1 shao3` — number; amount; somewhat<br>`duo1 shao5` **✓** — (phone number, student ID etc) what number?; how much?; how many? | `duo1 shao5` |
| 大夫 | `da4 fu1` — senior official (in imperial China)<br>`dai4 fu5` **✓** — doctor; physician | `dai4 fu5` |
| 大意 | `da4 yi4` **✓** — general idea; main idea<br>`da4 yi5` — careless | `da4 yi4` |
| 大方 | `da4 fang1` — a type of green tea; expert<br>`da4 fang5` **✓** — easy-mannered; generous | `da4 fang5` |
| 大都 | `da4 dou1` **✓** — also pr. [da4 du1]; for the most part<br>`da4 du1` — Dadu, capital of China during the Yuan Dynasty (1280-1368), modern day Beijing; for the most part | `da4 dou1` |
| 女人 | `nv3 ren2` **✓** — woman<br>`nv3 ren5` — wife | `nv3 ren2` |
| 好吃 | `hao3 chi1` **✓** — tasty; delicious<br>`hao4 chi1` — to be fond of eating; to be gluttonous | `hao3 chi1` |
| 好处 | `hao3 chu3` — easy to get along with<br>`hao3 chu5` **✓** — also pr. [hao3chu4]; benefit; advantage; merit | `hao3 chu5` |
| 妻子 | `qi1 zi3` — wife and children<br>`qi1 zi5` **✓** — wife | `qi1 zi5` |
| 媳妇 | `xi2 fu4` — daughter-in-law; wife of a younger brother or relative of the younger generation<br>`xi2 fu5` **✓** — (dialect) wife; (dialect) young married woman | `xi2 fu5` |
| 孙子 | `sun1 zi3` — Sun Tzu, also known as Sun Wu 孫武\|孙武[Sun1 Wu3] (c. 500 BC, dates of birth and death uncertain), general…<br>`sun1 zi5` **✓** — grandson; son's son | `sun1 zi5` |
| 对头 | `dui4 tou2` **✓** — correct; normal<br>`dui4 tou5` — (longstanding) opponent; adversary | `dui4 tou2` |
| 小子 | `xiao3 zi3` — (literary) youngster; (old) I, me (used in speaking to one's elders)<br>`xiao3 zi5` **✓** — (coll.) boy; (derog.) joker | `xiao3 zi5` |
| 尽快 | `jin3 kuai4` **✓** — as quickly as possible; as soon as possible<br>`jin4 kuai4` — see 儘快\|尽快[jin3 kuai4] | `jin3 kuai4` |
| 尽量 | `jin3 liang4` **✓** — as much as possible; to the greatest extent<br>`jin4 liang4` — as much as possible; to the greatest extent | `jin3 liang4` |
| 工夫 | `gong1 fu1` — (old) laborer<br>`gong1 fu5` **✓** — effort; labor | `gong1 fu5` |
| 当天 | `dang1 tian1` **✓** — on that day<br>`dang4 tian1` — the same day | `dang1 tian1` |
| 当年 | `dang1 nian2` **✓** — in those days; back then; in those years; to be in the prime of life<br>`dang4 nian2` — that very same year | `dang1 nian2` |
| 当时 | `dang1 shi2` **✓** — then; at that time<br>`dang4 shi2` — immediately; right then | `dang1 shi2` |
| 得了 | `de2 le5` — all right!; that's enough!<br>`de2 liao3` **✓** — (emphatically, in rhetorical questions) possible | `de2 liao3` |
| 得罪 | `de2 zui4` **✓** — excuse me! (formal); see also 得罪[de2 zui5]<br>`de2 zui5` — a faux pas; see also 得罪[de2 zui4] | `de2 zui4` |
| 恶心 | `e3 xin1` **✓** — disgust; nausea<br>`e4 xin1` — bad habit; vice | `e3 xin1` |
| 把手 | `ba3 shou3` — to shake hands<br>`ba3 shou5` **✓** — grip; handle | `ba3 shou5` |
| 播种 | `bo1 zhong3` — to sow seeds<br>`bo1 zhong4` **✓** — to grow (maize etc) from seed; to plant (maize etc) by sowing seed | `bo1 zhong4` |
| 故事 | `gu4 shi4` — old practice<br>`gu4 shi5` **✓** — narrative; story; tale | `gu4 shi5` |
| 教会 | `jiao1 hui4` — to show; to teach<br>`jiao4 hui4` **✓** — Christian church | `jiao4 hui4` |
| 教学 | `jiao1 xue2` **✓** — to teach (as a professor)<br>`jiao4 xue2` — CL:次[ci4]; teaching; instruction | `jiao1 xue2` |
| 本事 | `ben3 shi4` — original story; source material<br>`ben3 shi5` **✓** — ability; skill | `ben3 shi5` |
| 正当 | `zheng4 dang1` — just (when needed); timely<br>`zheng4 dang4` **✓** — fair; honest | `zheng4 dang4` |
| 温和 | `wen1 he2` **✓** — gentle; mild<br>`wen1 huo5` — lukewarm | `wen1 he2` |
| 澄清 | `cheng2 qing1` **✓** — clear (of liquid); limpid<br>`deng4 qing1` — precipitate (chemistry); to become clear (by precipitation of impurities) | `cheng2 qing1` |
| 照应 | `zhao4 ying4` **✓** — to correlate with; to correspond to<br>`zhao4 ying5` — to attend to; to look after | `zhao4 ying4` |
| 狮子 | `shi1 zi3` — Leo (star sign); Shihtzu township in Pingtung County 屏東縣\|屏东县[Ping2 dong1 Xian4], Taiwan<br>`shi1 zi5` **✓** — CL:隻\|只[zhi1],頭\|头[tou2]; lion | `shi1 zi5` |
| 琢磨 | `zhuo2 mo2` — to carve and polish (jade); to polish and refine a literary work<br>`zuo2 mo5` **✓** — Taiwan pr. [zhuo2 mo2]; to mull over | `zuo2 mo5` |
| 生意 | `sheng1 yi4` — life force; vitality<br>`sheng1 yi5` **✓** — CL:筆\|笔[bi3]; business | `sheng1 yi5` |
| 空心 | `kong1 xin1` **✓** — (of a basketball) to swish through (not touching the hoop); (of vegetables) to become hollow or spongy inside<br>`kong4 xin1` — on an empty stomach | `kong1 xin1` |
| 笼子 | `long2 zi5` **✓** — cage; basket; container<br>`long3 zi5` — large box; trunk; chest | `long2 zi5` |
| 管子 | `guan3 zi3` — Guanzi or Guan Zhong 管仲 (-645 BC), famous politician of Qi 齊國\|齐国 of Spring and Autumn period; Guanzi…<br>`guan3 zi5` **✓** — CL:根[gen1]; drinking straw | `guan3 zi5` |
| 精神 | `jing1 shen2` — CL:個\|个[ge4]; consciousness<br>`jing1 shen5` **✓** — good-looking; spirited | `jing1 shen5` |
| 结实 | `jie1 shi2` — to bear fruit<br>`jie1 shi5` **✓** — buff (physique); durable | `jie1 shi5` |
| 结果 | `jie1 guo3` **✓** — to bear fruit<br>`jie2 guo3` — in the end; as a result; outcome; result; consequence | `jie1 guo3` |
| 脊梁 | `ji3 liang2` **✓** — Taiwan pr. [ji3 liang5]; backbone<br>`ji3 liang5` — (coll.) back (of a human or other vertebrate) | `ji3 liang2` |
| 裁缝 | `cai2 feng2` — to make an item of clothing; to tailor<br>`cai2 feng5` **✓** — dressmaker; tailor | `cai2 feng5` |
| 言语 | `yan2 yu3` **✓** — (spoken) language; speech<br>`yan2 yu5` — to speak; to tell | `yan2 yu3` |
| 说法 | `shuo1 fa3` — to expound Buddhist teachings<br>`shuo1 fa5` **✓** — formulation; hypothesis | `shuo1 fa5` |
| 起来 | `qi3 lai5` **✓** — also pr. [qi3lai2]; to stand up; to get up<br>`qi5 lai5` — (after a perception verb, e.g. 看[kan4]) expressing preliminary judgment; (after a verb) indicating the… | `qi3 lai5` |
| 跟前 | `gen1 qian2` **✓** — (in) front; (in) sb's presence<br>`gen1 qian5` — (of children, parents etc) at one's side; living with one | `gen1 qian2` |
| 转动 | `zhuan3 dong4` — to swivel; to turn sth around<br>`zhuan4 dong4` **✓** — to gyrate; to move in a circle | `zhuan4 dong4` |
| 转向 | `zhuan3 xiang4` — fig. to change one's stance; to change direction<br>`zhuan4 xiang4` **✓** — to get lost; to lose one's way | `zhuan4 xiang4` |
| 过去 | `guo4 qu4` **✓** — (in the) past; former; previous; to go over; to pass by<br>`guo4 qu5` — (verb suffix) | `guo4 qu4` |
| 过来 | `guo4 lai2` **✓** — to be able to take care of; to come over<br>`guo4 lai5` — see 過來\|过来[guo4 lai2] | `guo4 lai2` |
| 重点 | `chong2 dian3` — to re-evaluate; to recount (e.g. results of election)<br>`zhong4 dian3` **✓** — important point; main point; focus; key (project etc) | `zhong4 dian3` |
| 高中 | `gao1 zhong1` **✓** — senior high school (abbr. for 高級中學\|高级中学[gao1 ji2 zhong1 xue2])<br>`gao1 zhong4` — to pass brilliantly (used in congratulatory fashion) | `gao1 zhong1` |

</details>

## Pinyin ⇄ Bopomofo reference

Mapping of each audio filename in pinyin to its bopomofo,
reproduced from the source notes.

Notes from the source: `v` represents `ü`, and `eh` represents `ê`.

<details>
<summary> Click to view table</summary>

| bopomofo | 漢拼 (Hanyu Pinyin) |
| --- | --- |
| ㄚ | a1 |
| ㄚˊ | a2 |
| ㄚˋ | a4 |
| ˙ㄚ | a5 |
| ㄞ | ai1 |
| ㄞˊ | ai2 |
| ㄞˇ | ai3 |
| ㄞˋ | ai4 |
| ㄢ | an1 |
| ㄢˊ | an2 |
| ㄢˇ | an3 |
| ㄢˋ | an4 |
| ㄤ | ang1 |
| ㄤˊ | ang2 |
| ㄤˇ | ang3 |
| ㄤˋ | ang4 |
| ㄠ | ao1 |
| ㄠˊ | ao2 |
| ㄠˇ | ao3 |
| ㄠˋ | ao4 |
| ㄅㄚ | ba1 |
| ㄅㄚˊ | ba2 |
| ㄅㄚˇ | ba3 |
| ㄅㄚˋ | ba4 |
| ˙ㄅㄚ | ba5 |
| ㄅㄞ | bai1 |
| ㄅㄞˊ | bai2 |
| ㄅㄞˇ | bai3 |
| ㄅㄞˋ | bai4 |
| ˙ㄅㄞ | bai5 |
| ㄅㄢ | ban1 |
| ㄅㄢˇ | ban3 |
| ㄅㄢˋ | ban4 |
| ㄅㄤ | bang1 |
| ㄅㄤˇ | bang3 |
| ㄅㄤˋ | bang4 |
| ㄅㄠ | bao1 |
| ㄅㄠˊ | bao2 |
| ㄅㄠˇ | bao3 |
| ㄅㄠˋ | bao4 |
| ㄅㄟ | bei1 |
| ㄅㄟˇ | bei3 |
| ㄅㄟˋ | bei4 |
| ˙ㄅㄟ | bei5 |
| ㄅㄣ | ben1 |
| ㄅㄣˇ | ben3 |
| ㄅㄣˋ | ben4 |
| ㄅㄥ | beng1 |
| ㄅㄥˊ | beng2 |
| ㄅㄥˇ | beng3 |
| ㄅㄥˋ | beng4 |
| ㄅㄧ | bi1 |
| ㄅㄧˊ | bi2 |
| ㄅㄧˇ | bi3 |
| ㄅㄧˋ | bi4 |
| ㄅㄧㄢ | bian1 |
| ㄅㄧㄢˊ | bian2 |
| ㄅㄧㄢˇ | bian3 |
| ㄅㄧㄢˋ | bian4 |
| ㄅㄧㄠ | biao1 |
| ㄅㄧㄠˇ | biao3 |
| ㄅㄧㄠˋ | biao4 |
| ㄅㄧㄝ | bie1 |
| ㄅㄧㄝˊ | bie2 |
| ㄅㄧㄝˇ | bie3 |
| ㄅㄧㄝˋ | bie4 |
| ㄅㄧㄣ | bin1 |
| ㄅㄧㄣˇ | bin3 |
| ㄅㄧㄣˋ | bin4 |
| ㄅㄧㄥ | bing1 |
| ㄅㄧㄥˇ | bing3 |
| ㄅㄧㄥˋ | bing4 |
| ㄅㄛ | bo1 |
| ㄅㄛˊ | bo2 |
| ㄅㄛˇ | bo3 |
| ㄅㄛˋ | bo4 |
| ˙ㄅㄛ | bo5 |
| ㄅㄨ | bu1 |
| ㄅㄨˊ | bu2 |
| ㄅㄨˇ | bu3 |
| ㄅㄨˋ | bu4 |
| ㄘㄚ | ca1 |
| ㄘㄚˇ | ca3 |
| ㄘㄚˋ | ca4 |
| ㄘㄞ | cai1 |
| ㄘㄞˊ | cai2 |
| ㄘㄞˇ | cai3 |
| ㄘㄞˋ | cai4 |
| ㄘㄢ | can1 |
| ㄘㄢˊ | can2 |
| ㄘㄢˇ | can3 |
| ㄘㄢˋ | can4 |
| ㄘㄤ | cang1 |
| ㄘㄤˊ | cang2 |
| ㄘㄤˇ | cang3 |
| ㄘㄤˋ | cang4 |
| ㄘㄠ | cao1 |
| ㄘㄠˊ | cao2 |
| ㄘㄠˇ | cao3 |
| ㄘㄠˋ | cao4 |
| ㄘㄜˋ | ce4 |
| ㄘㄣ | cen1 |
| ㄘㄣˊ | cen2 |
| ㄘㄥ | ceng1 |
| ㄘㄥˊ | ceng2 |
| ㄘㄥˇ | ceng3 |
| ㄘㄥˋ | ceng4 |
| ㄔㄚ | cha1 |
| ㄔㄚˊ | cha2 |
| ㄔㄚˇ | cha3 |
| ㄔㄚˋ | cha4 |
| ㄔㄞ | chai1 |
| ㄔㄞˊ | chai2 |
| ㄔㄞˇ | chai3 |
| ㄔㄞˋ | chai4 |
| ㄔㄢ | chan1 |
| ㄔㄢˊ | chan2 |
| ㄔㄢˇ | chan3 |
| ㄔㄢˋ | chan4 |
| ㄔㄤ | chang1 |
| ㄔㄤˊ | chang2 |
| ㄔㄤˇ | chang3 |
| ㄔㄤˋ | chang4 |
| ㄔㄠ | chao1 |
| ㄔㄠˊ | chao2 |
| ㄔㄠˇ | chao3 |
| ㄔㄠˋ | chao4 |
| ㄔㄜ | che1 |
| ㄔㄜˇ | che3 |
| ㄔㄜˋ | che4 |
| ㄔㄣ | chen1 |
| ㄔㄣˊ | chen2 |
| ㄔㄣˇ | chen3 |
| ㄔㄣˋ | chen4 |
| ˙ㄔㄣ | chen5 |
| ㄔㄥ | cheng1 |
| ㄔㄥˊ | cheng2 |
| ㄔㄥˇ | cheng3 |
| ㄔㄥˋ | cheng4 |
| ㄔ | chi1 |
| ㄔˊ | chi2 |
| ㄔˇ | chi3 |
| ㄔˋ | chi4 |
| ㄔㄨㄥ | chong1 |
| ㄔㄨㄥˊ | chong2 |
| ㄔㄨㄥˇ | chong3 |
| ㄔㄨㄥˋ | chong4 |
| ㄔㄡ | chou1 |
| ㄔㄡˊ | chou2 |
| ㄔㄡˇ | chou3 |
| ㄔㄡˋ | chou4 |
| ㄔㄨ | chu1 |
| ㄔㄨˊ | chu2 |
| ㄔㄨˇ | chu3 |
| ㄔㄨˋ | chu4 |
| ㄔㄨㄚ | chua1 |
| ㄔㄨㄚˇ | chua3 |
| ㄔㄨㄚˋ | chua4 |
| ㄔㄨㄞ | chuai1 |
| ㄔㄨㄞˊ | chuai2 |
| ㄔㄨㄞˇ | chuai3 |
| ㄔㄨㄞˋ | chuai4 |
| ㄔㄨㄢ | chuan1 |
| ㄔㄨㄢˊ | chuan2 |
| ㄔㄨㄢˇ | chuan3 |
| ㄔㄨㄢˋ | chuan4 |
| ㄔㄨㄤ | chuang1 |
| ㄔㄨㄤˊ | chuang2 |
| ㄔㄨㄤˇ | chuang3 |
| ㄔㄨㄤˋ | chuang4 |
| ㄔㄨㄟ | chui1 |
| ㄔㄨㄟˊ | chui2 |
| ㄔㄨㄟˇ | chui3 |
| ㄔㄨㄟˋ | chui4 |
| ㄔㄨㄣ | chun1 |
| ㄔㄨㄣˊ | chun2 |
| ㄔㄨㄣˇ | chun3 |
| ㄔㄨㄛ | chuo1 |
| ㄔㄨㄛˋ | chuo4 |
| ㄘ | ci1 |
| ㄘˊ | ci2 |
| ㄘˇ | ci3 |
| ㄘˋ | ci4 |
| ㄘㄨㄥ | cong1 |
| ㄘㄨㄥˊ | cong2 |
| ㄘㄨㄥˇ | cong3 |
| ㄘㄨㄥˋ | cong4 |
| ㄘㄡ | cou1 |
| ㄘㄡˊ | cou2 |
| ㄘㄡˇ | cou3 |
| ㄘㄡˋ | cou4 |
| ㄘㄨ | cu1 |
| ㄘㄨˊ | cu2 |
| ㄘㄨˇ | cu3 |
| ㄘㄨˋ | cu4 |
| ㄘㄨㄢ | cuan1 |
| ㄘㄨㄢˊ | cuan2 |
| ㄘㄨㄢˇ | cuan3 |
| ㄘㄨㄢˋ | cuan4 |
| ㄘㄨㄟ | cui1 |
| ㄘㄨㄟˇ | cui3 |
| ㄘㄨㄟˋ | cui4 |
| ㄘㄨㄣ | cun1 |
| ㄘㄨㄣˊ | cun2 |
| ㄘㄨㄣˇ | cun3 |
| ㄘㄨㄣˋ | cun4 |
| ㄘㄨㄛ | cuo1 |
| ㄘㄨㄛˊ | cuo2 |
| ㄘㄨㄛˇ | cuo3 |
| ㄘㄨㄛˋ | cuo4 |
| ㄉㄚ | da1 |
| ㄉㄚˊ | da2 |
| ㄉㄚˇ | da3 |
| ㄉㄚˋ | da4 |
| ˙ㄉㄚ | da5 |
| ㄉㄞ | dai1 |
| ㄉㄞˇ | dai3 |
| ㄉㄞˋ | dai4 |
| ㄉㄢ | dan1 |
| ㄉㄢˇ | dan3 |
| ㄉㄢˋ | dan4 |
| ㄉㄤ | dang1 |
| ㄉㄤˇ | dang3 |
| ㄉㄤˋ | dang4 |
| ㄉㄠ | dao1 |
| ㄉㄠˊ | dao2 |
| ㄉㄠˇ | dao3 |
| ㄉㄠˋ | dao4 |
| ㄉㄜ | de1 |
| ㄉㄜˊ | de2 |
| ˙ㄉㄜ | de5 |
| ㄉㄟˇ | dei3 |
| ㄉㄣˋ | den4 |
| ㄉㄥ | deng1 |
| ㄉㄥˇ | deng3 |
| ㄉㄥˋ | deng4 |
| ㄉㄧ | di1 |
| ㄉㄧˊ | di2 |
| ㄉㄧˇ | di3 |
| ㄉㄧˋ | di4 |
| ㄉㄧㄚˇ | dia3 |
| ㄉㄧㄢ | dian1 |
| ㄉㄧㄢˊ | dian2 |
| ㄉㄧㄢˇ | dian3 |
| ㄉㄧㄢˋ | dian4 |
| ㄉㄧㄠ | diao1 |
| ㄉㄧㄠˇ | diao3 |
| ㄉㄧㄠˋ | diao4 |
| ㄉㄧㄝ | die1 |
| ㄉㄧㄝˊ | die2 |
| ㄉㄧㄝˇ | die3 |
| ㄉㄧㄝˋ | die4 |
| ㄉㄧㄥ | ding1 |
| ㄉㄧㄥˊ | ding2 |
| ㄉㄧㄥˇ | ding3 |
| ㄉㄧㄥˋ | ding4 |
| ㄉㄧㄡ | diu1 |
| ㄉㄨㄥ | dong1 |
| ㄉㄨㄥˇ | dong3 |
| ㄉㄨㄥˋ | dong4 |
| ㄉㄡ | dou1 |
| ㄉㄡˊ | dou2 |
| ㄉㄡˇ | dou3 |
| ㄉㄡˋ | dou4 |
| ㄉㄨ | du1 |
| ㄉㄨˊ | du2 |
| ㄉㄨˇ | du3 |
| ㄉㄨˋ | du4 |
| ㄉㄨㄢ | duan1 |
| ㄉㄨㄢˇ | duan3 |
| ㄉㄨㄢˋ | duan4 |
| ㄉㄨㄟ | dui1 |
| ㄉㄨㄟˇ | dui3 |
| ㄉㄨㄟˋ | dui4 |
| ㄉㄨㄣ | dun1 |
| ㄉㄨㄣˇ | dun3 |
| ㄉㄨㄣˋ | dun4 |
| ㄉㄨㄛ | duo1 |
| ㄉㄨㄛˊ | duo2 |
| ㄉㄨㄛˇ | duo3 |
| ㄉㄨㄛˋ | duo4 |
| ˙ㄉㄨㄛ | duo5 |
| ㄜ | e1 |
| ㄜˊ | e2 |
| ㄜˇ | e3 |
| ㄜˋ | e4 |
| ㄝˊ | eh2 |
| ㄝˇ | eh3 |
| ㄝˋ | eh4 |
| ˙ㄝ | eh5 |
| ㄟˋ | ei4 |
| ㄣ | en1 |
| ㄣˊ | en2 |
| ㄣˇ | en3 |
| ㄣˋ | en4 |
| ˙ㄣ | en5 |
| ㄥ | eng1 |
| ㄥˋ | eng4 |
| ㄦ | er1 |
| ㄦˊ | er2 |
| ㄦˇ | er3 |
| ㄦˋ | er4 |
| ˙ㄦ | er5 |
| ㄈㄚ | fa1 |
| ㄈㄚˊ | fa2 |
| ㄈㄚˇ | fa3 |
| ㄈㄚˋ | fa4 |
| ㄈㄢ | fan1 |
| ㄈㄢˊ | fan2 |
| ㄈㄢˇ | fan3 |
| ㄈㄢˋ | fan4 |
| ㄈㄤ | fang1 |
| ㄈㄤˊ | fang2 |
| ㄈㄤˇ | fang3 |
| ㄈㄤˋ | fang4 |
| ㄈㄟ | fei1 |
| ㄈㄟˊ | fei2 |
| ㄈㄟˇ | fei3 |
| ㄈㄟˋ | fei4 |
| ㄈㄣ | fen1 |
| ㄈㄣˊ | fen2 |
| ㄈㄣˇ | fen3 |
| ㄈㄣˋ | fen4 |
| ˙ㄈㄣ | fen5 |
| ㄈㄥ | feng1 |
| ㄈㄥˊ | feng2 |
| ㄈㄥˇ | feng3 |
| ㄈㄥˋ | feng4 |
| ㄈㄧㄠˋ | fiao4 |
| ㄈㄛˊ | fo2 |
| ㄈㄡ | fou1 |
| ㄈㄡˊ | fou2 |
| ㄈㄡˇ | fou3 |
| ㄈㄡˋ | fou4 |
| ㄈㄨ | fu1 |
| ㄈㄨˊ | fu2 |
| ㄈㄨˇ | fu3 |
| ㄈㄨˋ | fu4 |
| ㄍㄚ | ga1 |
| ㄍㄚˊ | ga2 |
| ㄍㄚˇ | ga3 |
| ㄍㄚˋ | ga4 |
| ˙ㄍㄚ | ga5 |
| ㄍㄞ | gai1 |
| ㄍㄞˇ | gai3 |
| ㄍㄞˋ | gai4 |
| ㄍㄢ | gan1 |
| ㄍㄢˇ | gan3 |
| ㄍㄢˋ | gan4 |
| ㄍㄤ | gang1 |
| ㄍㄤˇ | gang3 |
| ㄍㄤˋ | gang4 |
| ㄍㄠ | gao1 |
| ㄍㄠˇ | gao3 |
| ㄍㄠˋ | gao4 |
| ㄍㄜ | ge1 |
| ㄍㄜˊ | ge2 |
| ㄍㄜˇ | ge3 |
| ㄍㄜˋ | ge4 |
| ˙ㄍㄜ | ge5 |
| ㄍㄟˇ | gei3 |
| ㄍㄣ | gen1 |
| ㄍㄣˊ | gen2 |
| ㄍㄣˇ | gen3 |
| ㄍㄣˋ | gen4 |
| ㄍㄥ | geng1 |
| ㄍㄥˇ | geng3 |
| ㄍㄥˋ | geng4 |
| ㄍㄨㄥ | gong1 |
| ㄍㄨㄥˊ | gong2 |
| ㄍㄨㄥˇ | gong3 |
| ㄍㄨㄥˋ | gong4 |
| ㄍㄡ | gou1 |
| ㄍㄡˇ | gou3 |
| ㄍㄡˋ | gou4 |
| ㄍㄨ | gu1 |
| ㄍㄨˊ | gu2 |
| ㄍㄨˇ | gu3 |
| ㄍㄨˋ | gu4 |
| ㄍㄨㄚ | gua1 |
| ㄍㄨㄚˊ | gua2 |
| ㄍㄨㄚˇ | gua3 |
| ㄍㄨㄚˋ | gua4 |
| ㄍㄨㄞ | guai1 |
| ㄍㄨㄞˇ | guai3 |
| ㄍㄨㄞˋ | guai4 |
| ㄍㄨㄢ | guan1 |
| ㄍㄨㄢˇ | guan3 |
| ㄍㄨㄢˋ | guan4 |
| ㄍㄨㄤ | guang1 |
| ㄍㄨㄤˇ | guang3 |
| ㄍㄨㄤˋ | guang4 |
| ㄍㄨㄜˊ | gue2 |
| ㄍㄨㄟ | gui1 |
| ㄍㄨㄟˇ | gui3 |
| ㄍㄨㄟˋ | gui4 |
| ㄍㄨㄣ | gun1 |
| ㄍㄨㄣˇ | gun3 |
| ㄍㄨㄣˋ | gun4 |
| ㄍㄨㄛ | guo1 |
| ㄍㄨㄛˊ | guo2 |
| ㄍㄨㄛˇ | guo3 |
| ㄍㄨㄛˋ | guo4 |
| ㄏㄚ | ha1 |
| ㄏㄚˊ | ha2 |
| ㄏㄚˇ | ha3 |
| ㄏㄞ | hai1 |
| ㄏㄞˊ | hai2 |
| ㄏㄞˇ | hai3 |
| ㄏㄞˋ | hai4 |
| ㄏㄢ | han1 |
| ㄏㄢˊ | han2 |
| ㄏㄢˇ | han3 |
| ㄏㄢˋ | han4 |
| ㄏㄤ | hang1 |
| ㄏㄤˊ | hang2 |
| ㄏㄤˇ | hang3 |
| ㄏㄤˋ | hang4 |
| ㄏㄠ | hao1 |
| ㄏㄠˊ | hao2 |
| ㄏㄠˇ | hao3 |
| ㄏㄠˋ | hao4 |
| ㄏㄜ | he1 |
| ㄏㄜˊ | he2 |
| ㄏㄜˇ | he3 |
| ㄏㄜˋ | he4 |
| ㄏㄟ | hei1 |
| ㄏㄟˇ | hei3 |
| ㄏㄣ | hen1 |
| ㄏㄣˊ | hen2 |
| ㄏㄣˇ | hen3 |
| ㄏㄣˋ | hen4 |
| ㄏㄥ | heng1 |
| ㄏㄥˊ | heng2 |
| ㄏㄥˋ | heng4 |
| ㄏㄨㄥ | hong1 |
| ㄏㄨㄥˊ | hong2 |
| ㄏㄨㄥˇ | hong3 |
| ㄏㄨㄥˋ | hong4 |
| ㄏㄡ | hou1 |
| ㄏㄡˊ | hou2 |
| ㄏㄡˇ | hou3 |
| ㄏㄡˋ | hou4 |
| ㄏㄨ | hu1 |
| ㄏㄨˊ | hu2 |
| ㄏㄨˇ | hu3 |
| ㄏㄨˋ | hu4 |
| ㄏㄨㄚ | hua1 |
| ㄏㄨㄚˊ | hua2 |
| ㄏㄨㄚˇ | hua3 |
| ㄏㄨㄚˋ | hua4 |
| ㄏㄨㄞˊ | huai2 |
| ㄏㄨㄞˋ | huai4 |
| ㄏㄨㄢ | huan1 |
| ㄏㄨㄢˊ | huan2 |
| ㄏㄨㄢˇ | huan3 |
| ㄏㄨㄢˋ | huan4 |
| ㄏㄨㄤ | huang1 |
| ㄏㄨㄤˊ | huang2 |
| ㄏㄨㄤˇ | huang3 |
| ㄏㄨㄤˋ | huang4 |
| ˙ㄏㄨㄤ | huang5 |
| ㄏㄨㄟ | hui1 |
| ㄏㄨㄟˊ | hui2 |
| ㄏㄨㄟˇ | hui3 |
| ㄏㄨㄟˋ | hui4 |
| ㄏㄨㄣ | hun1 |
| ㄏㄨㄣˊ | hun2 |
| ㄏㄨㄣˇ | hun3 |
| ㄏㄨㄣˋ | hun4 |
| ㄏㄨㄛ | huo1 |
| ㄏㄨㄛˊ | huo2 |
| ㄏㄨㄛˇ | huo3 |
| ㄏㄨㄛˋ | huo4 |
| ˙ㄏㄨㄛ | huo5 |
| ㄐㄧ | ji1 |
| ㄐㄧˊ | ji2 |
| ㄐㄧˇ | ji3 |
| ㄐㄧˋ | ji4 |
| ㄐㄧㄚ | jia1 |
| ㄐㄧㄚˊ | jia2 |
| ㄐㄧㄚˇ | jia3 |
| ㄐㄧㄚˋ | jia4 |
| ㄐㄧㄢ | jian1 |
| ㄐㄧㄢˇ | jian3 |
| ㄐㄧㄢˋ | jian4 |
| ㄐㄧㄤ | jiang1 |
| ㄐㄧㄤˊ | jiang2 |
| ㄐㄧㄤˇ | jiang3 |
| ㄐㄧㄤˋ | jiang4 |
| ㄐㄧㄠ | jiao1 |
| ㄐㄧㄠˊ | jiao2 |
| ㄐㄧㄠˇ | jiao3 |
| ㄐㄧㄠˋ | jiao4 |
| ㄐㄧㄝ | jie1 |
| ㄐㄧㄝˊ | jie2 |
| ㄐㄧㄝˇ | jie3 |
| ㄐㄧㄝˋ | jie4 |
| ˙ㄐㄧㄝ | jie5 |
| ㄐㄧㄣ | jin1 |
| ㄐㄧㄣˇ | jin3 |
| ㄐㄧㄣˋ | jin4 |
| ㄐㄧㄥ | jing1 |
| ㄐㄧㄥˇ | jing3 |
| ㄐㄧㄥˋ | jing4 |
| ㄐㄩㄥ | jiong1 |
| ㄐㄩㄥˇ | jiong3 |
| ㄐㄩㄥˋ | jiong4 |
| ㄐㄧㄡ | jiu1 |
| ㄐㄧㄡˇ | jiu3 |
| ㄐㄧㄡˋ | jiu4 |
| ㄐㄩ | ju1 |
| ㄐㄩˊ | ju2 |
| ㄐㄩˇ | ju3 |
| ㄐㄩˋ | ju4 |
| ㄐㄩㄢ | juan1 |
| ㄐㄩㄢˇ | juan3 |
| ㄐㄩㄢˋ | juan4 |
| ㄐㄩㄝ | jue1 |
| ㄐㄩㄝˊ | jue2 |
| ㄐㄩㄝˇ | jue3 |
| ㄐㄩㄝˋ | jue4 |
| ㄐㄩㄣ | jun1 |
| ㄐㄩㄣˊ | jun2 |
| ㄐㄩㄣˇ | jun3 |
| ㄐㄩㄣˋ | jun4 |
| ㄎㄚ | ka1 |
| ㄎㄚˇ | ka3 |
| ㄎㄚˋ | ka4 |
| ㄎㄞ | kai1 |
| ㄎㄞˇ | kai3 |
| ㄎㄞˋ | kai4 |
| ㄎㄢ | kan1 |
| ㄎㄢˇ | kan3 |
| ㄎㄢˋ | kan4 |
| ㄎㄤ | kang1 |
| ㄎㄤˊ | kang2 |
| ㄎㄤˇ | kang3 |
| ㄎㄤˋ | kang4 |
| ㄎㄠ | kao1 |
| ㄎㄠˇ | kao3 |
| ㄎㄠˋ | kao4 |
| ㄎㄜ | ke1 |
| ㄎㄜˊ | ke2 |
| ㄎㄜˇ | ke3 |
| ㄎㄜˋ | ke4 |
| ㄎㄣ | ken1 |
| ㄎㄣˇ | ken3 |
| ㄎㄣˋ | ken4 |
| ㄎㄥ | keng1 |
| ㄎㄥˇ | keng3 |
| ㄎㄨㄥ | kong1 |
| ㄎㄨㄥˇ | kong3 |
| ㄎㄨㄥˋ | kong4 |
| ㄎㄡ | kou1 |
| ㄎㄡˇ | kou3 |
| ㄎㄡˋ | kou4 |
| ㄎㄨ | ku1 |
| ㄎㄨˊ | ku2 |
| ㄎㄨˇ | ku3 |
| ㄎㄨˋ | ku4 |
| ㄎㄨㄚ | kua1 |
| ㄎㄨㄚˇ | kua3 |
| ㄎㄨㄚˋ | kua4 |
| ㄎㄨㄞ | kuai1 |
| ㄎㄨㄞˇ | kuai3 |
| ㄎㄨㄞˋ | kuai4 |
| ㄎㄨㄢ | kuan1 |
| ㄎㄨㄢˇ | kuan3 |
| ㄎㄨㄢˋ | kuan4 |
| ㄎㄨㄤ | kuang1 |
| ㄎㄨㄤˊ | kuang2 |
| ㄎㄨㄤˇ | kuang3 |
| ㄎㄨㄤˋ | kuang4 |
| ㄎㄨㄟ | kui1 |
| ㄎㄨㄟˊ | kui2 |
| ㄎㄨㄟˇ | kui3 |
| ㄎㄨㄟˋ | kui4 |
| ㄎㄨㄣ | kun1 |
| ㄎㄨㄣˇ | kun3 |
| ㄎㄨㄣˋ | kun4 |
| ㄎㄨㄛˋ | kuo4 |
| ㄌㄚ | la1 |
| ㄌㄚˊ | la2 |
| ㄌㄚˇ | la3 |
| ㄌㄚˋ | la4 |
| ˙ㄌㄚ | la5 |
| ㄌㄞˊ | lai2 |
| ㄌㄞˇ | lai3 |
| ㄌㄞˋ | lai4 |
| ㄌㄢˊ | lan2 |
| ㄌㄢˇ | lan3 |
| ㄌㄢˋ | lan4 |
| ㄌㄤ | lang1 |
| ㄌㄤˊ | lang2 |
| ㄌㄤˇ | lang3 |
| ㄌㄤˋ | lang4 |
| ㄌㄠ | lao1 |
| ㄌㄠˊ | lao2 |
| ㄌㄠˇ | lao3 |
| ㄌㄠˋ | lao4 |
| ㄌㄜ | le1 |
| ㄌㄜˊ | le2 |
| ㄌㄜˋ | le4 |
| ˙ㄌㄜ | le5 |
| ㄌㄟ | lei1 |
| ㄌㄟˊ | lei2 |
| ㄌㄟˇ | lei3 |
| ㄌㄟˋ | lei4 |
| ˙ㄌㄟ | lei5 |
| ㄌㄥ | leng1 |
| ㄌㄥˊ | leng2 |
| ㄌㄥˇ | leng3 |
| ㄌㄥˋ | leng4 |
| ㄌㄧ | li1 |
| ㄌㄧˊ | li2 |
| ㄌㄧˇ | li3 |
| ㄌㄧˋ | li4 |
| ˙ㄌㄧ | li5 |
| ㄌㄧㄚˇ | lia3 |
| ㄌㄧㄢ | lian1 |
| ㄌㄧㄢˊ | lian2 |
| ㄌㄧㄢˇ | lian3 |
| ㄌㄧㄢˋ | lian4 |
| ㄌㄧㄤˊ | liang2 |
| ㄌㄧㄤˇ | liang3 |
| ㄌㄧㄤˋ | liang4 |
| ㄌㄧㄠ | liao1 |
| ㄌㄧㄠˊ | liao2 |
| ㄌㄧㄠˇ | liao3 |
| ㄌㄧㄠˋ | liao4 |
| ㄌㄧㄝ | lie1 |
| ㄌㄧㄝˊ | lie2 |
| ㄌㄧㄝˇ | lie3 |
| ㄌㄧㄝˋ | lie4 |
| ㄌㄧㄣˊ | lin2 |
| ㄌㄧㄣˇ | lin3 |
| ㄌㄧㄣˋ | lin4 |
| ㄌㄧㄥ | ling1 |
| ㄌㄧㄥˊ | ling2 |
| ㄌㄧㄥˇ | ling3 |
| ㄌㄧㄥˋ | ling4 |
| ㄌㄧㄡ | liu1 |
| ㄌㄧㄡˊ | liu2 |
| ㄌㄧㄡˇ | liu3 |
| ㄌㄧㄡˋ | liu4 |
| ㄌㄛ | lo1 |
| ˙ㄌㄛ | lo5 |
| ㄌㄨㄥ | long1 |
| ㄌㄨㄥˊ | long2 |
| ㄌㄨㄥˇ | long3 |
| ㄌㄨㄥˋ | long4 |
| ㄌㄡ | lou1 |
| ㄌㄡˊ | lou2 |
| ㄌㄡˇ | lou3 |
| ㄌㄡˋ | lou4 |
| ˙ㄌㄡ | lou5 |
| ㄌㄨ | lu1 |
| ㄌㄨˊ | lu2 |
| ㄌㄨˇ | lu3 |
| ㄌㄨˋ | lu4 |
| ㄌㄨㄢˊ | luan2 |
| ㄌㄨㄢˇ | luan3 |
| ㄌㄨㄢˋ | luan4 |
| ㄌㄨㄣ | lun1 |
| ㄌㄨㄣˊ | lun2 |
| ㄌㄨㄣˇ | lun3 |
| ㄌㄨㄣˋ | lun4 |
| ㄌㄨㄛ | luo1 |
| ㄌㄨㄛˊ | luo2 |
| ㄌㄨㄛˇ | luo3 |
| ㄌㄨㄛˋ | luo4 |
| ˙ㄌㄨㄛ | luo5 |
| ㄌㄩ | lv1 |
| ㄌㄩˊ | lv2 |
| ㄌㄩˇ | lv3 |
| ㄌㄩˋ | lv4 |
| ㄌㄩㄢˊ | lvan2 |
| ㄌㄩㄢˇ | lvan3 |
| ㄌㄩㄝ | lve1 |
| ㄌㄩㄝˇ | lve3 |
| ㄌㄩㄝˋ | lve4 |
| ㄇㄚ | ma1 |
| ㄇㄚˊ | ma2 |
| ㄇㄚˇ | ma3 |
| ㄇㄚˋ | ma4 |
| ˙ㄇㄚ | ma5 |
| ㄇㄞ | mai1 |
| ㄇㄞˊ | mai2 |
| ㄇㄞˇ | mai3 |
| ㄇㄞˋ | mai4 |
| ㄇㄢ | man1 |
| ㄇㄢˊ | man2 |
| ㄇㄢˇ | man3 |
| ㄇㄢˋ | man4 |
| ㄇㄤ | mang1 |
| ㄇㄤˊ | mang2 |
| ㄇㄤˇ | mang3 |
| ㄇㄤˋ | mang4 |
| ㄇㄠ | mao1 |
| ㄇㄠˊ | mao2 |
| ㄇㄠˇ | mao3 |
| ㄇㄠˋ | mao4 |
| ㄇㄜ | me1 |
| ㄇㄜˋ | me4 |
| ˙ㄇㄜ | me5 |
| ㄇㄟˊ | mei2 |
| ㄇㄟˇ | mei3 |
| ㄇㄟˋ | mei4 |
| ㄇㄣ | men1 |
| ㄇㄣˊ | men2 |
| ㄇㄣˇ | men3 |
| ㄇㄣˋ | men4 |
| ˙ㄇㄣ | men5 |
| ㄇㄥ | meng1 |
| ㄇㄥˊ | meng2 |
| ㄇㄥˇ | meng3 |
| ㄇㄥˋ | meng4 |
| ㄇㄧ | mi1 |
| ㄇㄧˊ | mi2 |
| ㄇㄧˇ | mi3 |
| ㄇㄧˋ | mi4 |
| ㄇㄧㄢ | mian1 |
| ㄇㄧㄢˊ | mian2 |
| ㄇㄧㄢˇ | mian3 |
| ㄇㄧㄢˋ | mian4 |
| ㄇㄧㄠ | miao1 |
| ㄇㄧㄠˊ | miao2 |
| ㄇㄧㄠˇ | miao3 |
| ㄇㄧㄠˋ | miao4 |
| ㄇㄧㄝ | mie1 |
| ㄇㄧㄝˊ | mie2 |
| ㄇㄧㄝˋ | mie4 |
| ㄇㄧㄣ | min1 |
| ㄇㄧㄣˊ | min2 |
| ㄇㄧㄣˇ | min3 |
| ㄇㄧㄥˊ | ming2 |
| ㄇㄧㄥˇ | ming3 |
| ㄇㄧㄥˋ | ming4 |
| ㄇㄧㄡˊ | miu2 |
| ㄇㄧㄡˇ | miu3 |
| ㄇㄧㄡˋ | miu4 |
| ㄇㄛ | mo1 |
| ㄇㄛˊ | mo2 |
| ㄇㄛˇ | mo3 |
| ㄇㄛˋ | mo4 |
| ˙ㄇㄛ | mo5 |
| ㄇㄡˊ | mou2 |
| ㄇㄡˇ | mou3 |
| ㄇㄡˋ | mou4 |
| ㄇㄨˊ | mu2 |
| ㄇㄨˇ | mu3 |
| ㄇㄨˋ | mu4 |
| ㄋㄚ | na1 |
| ㄋㄚˊ | na2 |
| ㄋㄚˇ | na3 |
| ㄋㄚˋ | na4 |
| ˙ㄋㄚ | na5 |
| ㄋㄞˊ | nai2 |
| ㄋㄞˇ | nai3 |
| ㄋㄞˋ | nai4 |
| ㄋㄢ | nan1 |
| ㄋㄢˊ | nan2 |
| ㄋㄢˇ | nan3 |
| ㄋㄢˋ | nan4 |
| ㄋㄤ | nang1 |
| ㄋㄤˊ | nang2 |
| ㄋㄤˇ | nang3 |
| ㄋㄤˋ | nang4 |
| ˙ㄋㄤ | nang5 |
| ㄋㄠ | nao1 |
| ㄋㄠˊ | nao2 |
| ㄋㄠˇ | nao3 |
| ㄋㄠˋ | nao4 |
| ㄋㄜˋ | ne4 |
| ˙ㄋㄜ | ne5 |
| ㄋㄟˊ | nei2 |
| ㄋㄟˇ | nei3 |
| ㄋㄟˋ | nei4 |
| ㄋㄣˇ | nen3 |
| ㄋㄣˋ | nen4 |
| ㄋㄥˊ | neng2 |
| ㄋㄥˇ | neng3 |
| ㄋㄧ | ni1 |
| ㄋㄧˊ | ni2 |
| ㄋㄧˇ | ni3 |
| ㄋㄧˋ | ni4 |
| ㄋㄧㄢ | nian1 |
| ㄋㄧㄢˊ | nian2 |
| ㄋㄧㄢˇ | nian3 |
| ㄋㄧㄢˋ | nian4 |
| ㄋㄧㄤˊ | niang2 |
| ㄋㄧㄤˇ | niang3 |
| ㄋㄧㄤˋ | niang4 |
| ㄋㄧㄠˇ | niao3 |
| ㄋㄧㄠˋ | niao4 |
| ㄋㄧㄝ | nie1 |
| ㄋㄧㄝˊ | nie2 |
| ㄋㄧㄝˋ | nie4 |
| ㄋㄧㄣ | nin1 |
| ㄋㄧㄣˊ | nin2 |
| ㄋㄧㄣˇ | nin3 |
| ㄋㄧㄣˋ | nin4 |
| ㄋㄧㄥˊ | ning2 |
| ㄋㄧㄥˇ | ning3 |
| ㄋㄧㄥˋ | ning4 |
| ㄋㄧㄡ | niu1 |
| ㄋㄧㄡˊ | niu2 |
| ㄋㄧㄡˇ | niu3 |
| ㄋㄧㄡˋ | niu4 |
| ㄋㄨㄥˊ | nong2 |
| ㄋㄨㄥˇ | nong3 |
| ㄋㄨㄥˋ | nong4 |
| ㄋㄡˊ | nou2 |
| ㄋㄡˇ | nou3 |
| ㄋㄡˋ | nou4 |
| ㄋㄨˊ | nu2 |
| ㄋㄨˇ | nu3 |
| ㄋㄨˋ | nu4 |
| ㄋㄨㄢˊ | nuan2 |
| ㄋㄨㄢˇ | nuan3 |
| ㄋㄨㄢˋ | nuan4 |
| ㄋㄨㄟˊ | nui2 |
| ㄋㄨㄣˊ | nun2 |
| ㄋㄨㄛˊ | nuo2 |
| ㄋㄨㄛˇ | nuo3 |
| ㄋㄨㄛˋ | nuo4 |
| ㄋㄩˊ | nv2 |
| ㄋㄩˇ | nv3 |
| ㄋㄩˋ | nv4 |
| ㄋㄩㄝˋ | nve4 |
| ㄛ | o1 |
| ㄛˊ | o2 |
| ㄛˇ | o3 |
| ㄡ | ou1 |
| ㄡˊ | ou2 |
| ㄡˇ | ou3 |
| ㄡˋ | ou4 |
| ˙ㄡ | ou5 |
| ㄆㄚ | pa1 |
| ㄆㄚˊ | pa2 |
| ㄆㄚˇ | pa3 |
| ㄆㄚˋ | pa4 |
| ˙ㄆㄚ | pa5 |
| ㄆㄞ | pai1 |
| ㄆㄞˊ | pai2 |
| ㄆㄞˇ | pai3 |
| ㄆㄞˋ | pai4 |
| ㄆㄢ | pan1 |
| ㄆㄢˊ | pan2 |
| ㄆㄢˇ | pan3 |
| ㄆㄢˋ | pan4 |
| ㄆㄤ | pang1 |
| ㄆㄤˊ | pang2 |
| ㄆㄤˇ | pang3 |
| ㄆㄤˋ | pang4 |
| ㄆㄠ | pao1 |
| ㄆㄠˊ | pao2 |
| ㄆㄠˇ | pao3 |
| ㄆㄠˋ | pao4 |
| ㄆㄟ | pei1 |
| ㄆㄟˊ | pei2 |
| ㄆㄟˇ | pei3 |
| ㄆㄟˋ | pei4 |
| ㄆㄣ | pen1 |
| ㄆㄣˊ | pen2 |
| ㄆㄣˇ | pen3 |
| ㄆㄣˋ | pen4 |
| ㄆㄥ | peng1 |
| ㄆㄥˊ | peng2 |
| ㄆㄥˇ | peng3 |
| ㄆㄥˋ | peng4 |
| ㄆㄧ | pi1 |
| ㄆㄧˊ | pi2 |
| ㄆㄧˇ | pi3 |
| ㄆㄧˋ | pi4 |
| ㄆㄧㄚ | pia1 |
| ㄆㄧㄢ | pian1 |
| ㄆㄧㄢˊ | pian2 |
| ㄆㄧㄢˇ | pian3 |
| ㄆㄧㄢˋ | pian4 |
| ㄆㄧㄠ | piao1 |
| ㄆㄧㄠˊ | piao2 |
| ㄆㄧㄠˇ | piao3 |
| ㄆㄧㄠˋ | piao4 |
| ㄆㄧㄝ | pie1 |
| ㄆㄧㄝˇ | pie3 |
| ㄆㄧㄝˋ | pie4 |
| ㄆㄧㄣ | pin1 |
| ㄆㄧㄣˊ | pin2 |
| ㄆㄧㄣˇ | pin3 |
| ㄆㄧㄣˋ | pin4 |
| ㄆㄧㄥ | ping1 |
| ㄆㄧㄥˊ | ping2 |
| ㄆㄧㄥˇ | ping3 |
| ㄆㄧㄥˋ | ping4 |
| ㄆㄛ | po1 |
| ㄆㄛˊ | po2 |
| ㄆㄛˇ | po3 |
| ㄆㄛˋ | po4 |
| ㄆㄡ | pou1 |
| ㄆㄡˊ | pou2 |
| ㄆㄡˇ | pou3 |
| ㄆㄡˋ | pou4 |
| ㄆㄨ | pu1 |
| ㄆㄨˊ | pu2 |
| ㄆㄨˇ | pu3 |
| ㄆㄨˋ | pu4 |
| ˙ㄑ | q5 |
| ㄑㄧ | qi1 |
| ㄑㄧˊ | qi2 |
| ㄑㄧˇ | qi3 |
| ㄑㄧˋ | qi4 |
| ㄑㄧㄚ | qia1 |
| ㄑㄧㄚˊ | qia2 |
| ㄑㄧㄚˇ | qia3 |
| ㄑㄧㄚˋ | qia4 |
| ㄑㄧㄢ | qian1 |
| ㄑㄧㄢˊ | qian2 |
| ㄑㄧㄢˇ | qian3 |
| ㄑㄧㄢˋ | qian4 |
| ㄑㄧㄤ | qiang1 |
| ㄑㄧㄤˊ | qiang2 |
| ㄑㄧㄤˇ | qiang3 |
| ㄑㄧㄤˋ | qiang4 |
| ㄑㄧㄠ | qiao1 |
| ㄑㄧㄠˊ | qiao2 |
| ㄑㄧㄠˇ | qiao3 |
| ㄑㄧㄠˋ | qiao4 |
| ㄑㄧㄝ | qie1 |
| ㄑㄧㄝˊ | qie2 |
| ㄑㄧㄝˇ | qie3 |
| ㄑㄧㄝˋ | qie4 |
| ㄑㄧㄣ | qin1 |
| ㄑㄧㄣˊ | qin2 |
| ㄑㄧㄣˇ | qin3 |
| ㄑㄧㄣˋ | qin4 |
| ㄑㄧㄥ | qing1 |
| ㄑㄧㄥˊ | qing2 |
| ㄑㄧㄥˇ | qing3 |
| ㄑㄧㄥˋ | qing4 |
| ㄑㄩㄥ | qiong1 |
| ㄑㄩㄥˊ | qiong2 |
| ㄑㄩㄥˇ | qiong3 |
| ㄑㄩㄥˋ | qiong4 |
| ㄑㄧㄡ | qiu1 |
| ㄑㄧㄡˊ | qiu2 |
| ㄑㄧㄡˇ | qiu3 |
| ㄑㄧㄡˋ | qiu4 |
| ㄑㄩ | qu1 |
| ㄑㄩˊ | qu2 |
| ㄑㄩˇ | qu3 |
| ㄑㄩˋ | qu4 |
| ㄑㄩㄢ | quan1 |
| ㄑㄩㄢˊ | quan2 |
| ㄑㄩㄢˇ | quan3 |
| ㄑㄩㄢˋ | quan4 |
| ㄑㄩㄝ | que1 |
| ㄑㄩㄝˊ | que2 |
| ㄑㄩㄝˋ | que4 |
| ㄑㄩㄣ | qun1 |
| ㄑㄩㄣˊ | qun2 |
| ㄑㄩㄣˇ | qun3 |
| ㄑㄩㄣˋ | qun4 |
| ㄖㄢˊ | ran2 |
| ㄖㄢˇ | ran3 |
| ㄖㄢˋ | ran4 |
| ㄖㄤ | rang1 |
| ㄖㄤˊ | rang2 |
| ㄖㄤˇ | rang3 |
| ㄖㄤˋ | rang4 |
| ㄖㄠˊ | rao2 |
| ㄖㄠˇ | rao3 |
| ㄖㄠˋ | rao4 |
| ㄖㄜˇ | re3 |
| ㄖㄜˋ | re4 |
| ㄖㄣˊ | ren2 |
| ㄖㄣˇ | ren3 |
| ㄖㄣˋ | ren4 |
| ㄖㄥ | reng1 |
| ㄖㄥˊ | reng2 |
| ㄖㄥˇ | reng3 |
| ㄖㄥˋ | reng4 |
| ㄖˋ | ri4 |
| ㄖㄨㄥˊ | rong2 |
| ㄖㄨㄥˇ | rong3 |
| ㄖㄨㄥˋ | rong4 |
| ㄖㄡˊ | rou2 |
| ㄖㄡˇ | rou3 |
| ㄖㄡˋ | rou4 |
| ㄖㄨˊ | ru2 |
| ㄖㄨˇ | ru3 |
| ㄖㄨˋ | ru4 |
| ㄖㄨㄢˊ | ruan2 |
| ㄖㄨㄢˇ | ruan3 |
| ㄖㄨㄢˋ | ruan4 |
| ㄖㄨㄟˊ | rui2 |
| ㄖㄨㄟˇ | rui3 |
| ㄖㄨㄟˋ | rui4 |
| ㄖㄨㄣˊ | run2 |
| ㄖㄨㄣˇ | run3 |
| ㄖㄨㄣˋ | run4 |
| ㄖㄨㄛˊ | ruo2 |
| ㄖㄨㄛˋ | ruo4 |
| ㄙㄚ | sa1 |
| ㄙㄚˇ | sa3 |
| ㄙㄚˋ | sa4 |
| ˙ㄙㄚ | sa5 |
| ㄙㄞ | sai1 |
| ㄙㄞˊ | sai2 |
| ㄙㄞˇ | sai3 |
| ㄙㄞˋ | sai4 |
| ㄙㄢ | san1 |
| ㄙㄢˇ | san3 |
| ㄙㄢˋ | san4 |
| ㄙㄤ | sang1 |
| ㄙㄤˇ | sang3 |
| ㄙㄤˋ | sang4 |
| ㄙㄠ | sao1 |
| ㄙㄠˇ | sao3 |
| ㄙㄠˋ | sao4 |
| ㄙㄜ | se1 |
| ㄙㄜˋ | se4 |
| ㄙㄟ | sei1 |
| ㄙㄣ | sen1 |
| ㄙㄣˇ | sen3 |
| ㄙㄥ | seng1 |
| ㄙㄥˋ | seng4 |
| ㄕㄚ | sha1 |
| ㄕㄚˊ | sha2 |
| ㄕㄚˇ | sha3 |
| ㄕㄚˋ | sha4 |
| ˙ㄕㄚ | sha5 |
| ㄕㄞ | shai1 |
| ㄕㄞˇ | shai3 |
| ㄕㄞˋ | shai4 |
| ㄕㄢ | shan1 |
| ㄕㄢˊ | shan2 |
| ㄕㄢˇ | shan3 |
| ㄕㄢˋ | shan4 |
| ㄕㄤ | shang1 |
| ㄕㄤˇ | shang3 |
| ㄕㄤˋ | shang4 |
| ˙ㄕㄤ | shang5 |
| ㄕㄠ | shao1 |
| ㄕㄠˊ | shao2 |
| ㄕㄠˇ | shao3 |
| ㄕㄠˋ | shao4 |
| ㄕㄜ | she1 |
| ㄕㄜˊ | she2 |
| ㄕㄜˇ | she3 |
| ㄕㄜˋ | she4 |
| ㄕㄟˊ | shei2 |
| ㄕㄣ | shen1 |
| ㄕㄣˊ | shen2 |
| ㄕㄣˇ | shen3 |
| ㄕㄣˋ | shen4 |
| ㄕㄥ | sheng1 |
| ㄕㄥˊ | sheng2 |
| ㄕㄥˇ | sheng3 |
| ㄕㄥˋ | sheng4 |
| ㄕ | shi1 |
| ㄕˊ | shi2 |
| ㄕˇ | shi3 |
| ㄕˋ | shi4 |
| ˙ㄕ | shi5 |
| ㄕㄡ | shou1 |
| ㄕㄡˊ | shou2 |
| ㄕㄡˇ | shou3 |
| ㄕㄡˋ | shou4 |
| ㄕㄨ | shu1 |
| ㄕㄨˊ | shu2 |
| ㄕㄨˇ | shu3 |
| ㄕㄨˋ | shu4 |
| ㄕㄨㄚ | shua1 |
| ㄕㄨㄚˇ | shua3 |
| ㄕㄨㄚˋ | shua4 |
| ㄕㄨㄞ | shuai1 |
| ㄕㄨㄞˇ | shuai3 |
| ㄕㄨㄞˋ | shuai4 |
| ㄕㄨㄢ | shuan1 |
| ㄕㄨㄢˋ | shuan4 |
| ㄕㄨㄤ | shuang1 |
| ㄕㄨㄤˊ | shuang2 |
| ㄕㄨㄤˇ | shuang3 |
| ㄕㄨㄤˋ | shuang4 |
| ㄕㄨㄟ | shui1 |
| ㄕㄨㄟˊ | shui2 |
| ㄕㄨㄟˇ | shui3 |
| ㄕㄨㄟˋ | shui4 |
| ㄕㄨㄣˇ | shun3 |
| ㄕㄨㄣˋ | shun4 |
| ㄕㄨㄛ | shuo1 |
| ㄕㄨㄛˋ | shuo4 |
| ㄙ | si1 |
| ㄙˇ | si3 |
| ㄙˋ | si4 |
| ㄙㄨㄥ | song1 |
| ㄙㄨㄥˊ | song2 |
| ㄙㄨㄥˇ | song3 |
| ㄙㄨㄥˋ | song4 |
| ㄙㄡ | sou1 |
| ㄙㄡˇ | sou3 |
| ㄙㄡˋ | sou4 |
| ㄙㄨ | su1 |
| ㄙㄨˊ | su2 |
| ㄙㄨˇ | su3 |
| ㄙㄨˋ | su4 |
| ㄙㄨㄢ | suan1 |
| ㄙㄨㄢˇ | suan3 |
| ㄙㄨㄢˋ | suan4 |
| ㄙㄨㄟ | sui1 |
| ㄙㄨㄟˊ | sui2 |
| ㄙㄨㄟˇ | sui3 |
| ㄙㄨㄟˋ | sui4 |
| ㄙㄨㄣ | sun1 |
| ㄙㄨㄣˇ | sun3 |
| ㄙㄨㄣˋ | sun4 |
| ㄙㄨㄛ | suo1 |
| ㄙㄨㄛˊ | suo2 |
| ㄙㄨㄛˇ | suo3 |
| ㄙㄨㄛˋ | suo4 |
| ㄊㄚ | ta1 |
| ㄊㄚˇ | ta3 |
| ㄊㄚˋ | ta4 |
| ㄊㄞ | tai1 |
| ㄊㄞˊ | tai2 |
| ㄊㄞˇ | tai3 |
| ㄊㄞˋ | tai4 |
| ˙ㄊㄞ | tai5 |
| ㄊㄢ | tan1 |
| ㄊㄢˊ | tan2 |
| ㄊㄢˇ | tan3 |
| ㄊㄢˋ | tan4 |
| ㄊㄤ | tang1 |
| ㄊㄤˊ | tang2 |
| ㄊㄤˇ | tang3 |
| ㄊㄤˋ | tang4 |
| ㄊㄠ | tao1 |
| ㄊㄠˊ | tao2 |
| ㄊㄠˇ | tao3 |
| ㄊㄠˋ | tao4 |
| ˙ㄊㄠ | tao5 |
| ㄊㄜˋ | te4 |
| ㄊㄥ | teng1 |
| ㄊㄥˊ | teng2 |
| ㄊㄥˋ | teng4 |
| ㄊㄧ | ti1 |
| ㄊㄧˊ | ti2 |
| ㄊㄧˇ | ti3 |
| ㄊㄧˋ | ti4 |
| ㄊㄧㄢ | tian1 |
| ㄊㄧㄢˊ | tian2 |
| ㄊㄧㄢˇ | tian3 |
| ㄊㄧㄢˋ | tian4 |
| ㄊㄧㄠ | tiao1 |
| ㄊㄧㄠˊ | tiao2 |
| ㄊㄧㄠˇ | tiao3 |
| ㄊㄧㄠˋ | tiao4 |
| ㄊㄧㄝ | tie1 |
| ㄊㄧㄝˊ | tie2 |
| ㄊㄧㄝˇ | tie3 |
| ㄊㄧㄝˋ | tie4 |
| ㄊㄧㄥ | ting1 |
| ㄊㄧㄥˊ | ting2 |
| ㄊㄧㄥˇ | ting3 |
| ㄊㄧㄥˋ | ting4 |
| ㄊㄨㄥ | tong1 |
| ㄊㄨㄥˊ | tong2 |
| ㄊㄨㄥˇ | tong3 |
| ㄊㄨㄥˋ | tong4 |
| ㄊㄡ | tou1 |
| ㄊㄡˊ | tou2 |
| ㄊㄡˇ | tou3 |
| ㄊㄡˋ | tou4 |
| ˙ㄊㄡ | tou5 |
| ㄊㄨ | tu1 |
| ㄊㄨˊ | tu2 |
| ㄊㄨˇ | tu3 |
| ㄊㄨˋ | tu4 |
| ㄊㄨㄢ | tuan1 |
| ㄊㄨㄢˊ | tuan2 |
| ㄊㄨㄢˇ | tuan3 |
| ㄊㄨㄢˋ | tuan4 |
| ㄊㄨㄟ | tui1 |
| ㄊㄨㄟˊ | tui2 |
| ㄊㄨㄟˇ | tui3 |
| ㄊㄨㄟˋ | tui4 |
| ㄊㄨㄣ | tun1 |
| ㄊㄨㄣˊ | tun2 |
| ㄊㄨㄣˇ | tun3 |
| ㄊㄨㄣˋ | tun4 |
| ㄊㄨㄛ | tuo1 |
| ㄊㄨㄛˊ | tuo2 |
| ㄊㄨㄛˇ | tuo3 |
| ㄊㄨㄛˋ | tuo4 |
| ㄨㄚ | wa1 |
| ㄨㄚˊ | wa2 |
| ㄨㄚˇ | wa3 |
| ㄨㄚˋ | wa4 |
| ˙ㄨㄚ | wa5 |
| ㄨㄞ | wai1 |
| ㄨㄞˇ | wai3 |
| ㄨㄞˋ | wai4 |
| ㄨㄢ | wan1 |
| ㄨㄢˊ | wan2 |
| ㄨㄢˇ | wan3 |
| ㄨㄢˋ | wan4 |
| ㄨㄤ | wang1 |
| ㄨㄤˊ | wang2 |
| ㄨㄤˇ | wang3 |
| ㄨㄤˋ | wang4 |
| ㄨㄟ | wei1 |
| ㄨㄟˊ | wei2 |
| ㄨㄟˇ | wei3 |
| ㄨㄟˋ | wei4 |
| ㄨㄣ | wen1 |
| ㄨㄣˊ | wen2 |
| ㄨㄣˇ | wen3 |
| ㄨㄣˋ | wen4 |
| ㄨㄥ | weng1 |
| ㄨㄥˇ | weng3 |
| ㄨㄥˋ | weng4 |
| ㄨㄛ | wo1 |
| ㄨㄛˇ | wo3 |
| ㄨㄛˋ | wo4 |
| ㄨ | wu1 |
| ㄨˊ | wu2 |
| ㄨˇ | wu3 |
| ㄨˋ | wu4 |
| ㄒㄧ | xi1 |
| ㄒㄧˊ | xi2 |
| ㄒㄧˇ | xi3 |
| ㄒㄧˋ | xi4 |
| ㄒㄧㄚ | xia1 |
| ㄒㄧㄚˊ | xia2 |
| ㄒㄧㄚˇ | xia3 |
| ㄒㄧㄚˋ | xia4 |
| ㄒㄧㄢ | xian1 |
| ㄒㄧㄢˊ | xian2 |
| ㄒㄧㄢˇ | xian3 |
| ㄒㄧㄢˋ | xian4 |
| ㄒㄧㄤ | xiang1 |
| ㄒㄧㄤˊ | xiang2 |
| ㄒㄧㄤˇ | xiang3 |
| ㄒㄧㄤˋ | xiang4 |
| ㄒㄧㄠ | xiao1 |
| ㄒㄧㄠˊ | xiao2 |
| ㄒㄧㄠˇ | xiao3 |
| ㄒㄧㄠˋ | xiao4 |
| ㄒㄧㄝ | xie1 |
| ㄒㄧㄝˊ | xie2 |
| ㄒㄧㄝˇ | xie3 |
| ㄒㄧㄝˋ | xie4 |
| ㄒㄧㄣ | xin1 |
| ㄒㄧㄣˊ | xin2 |
| ㄒㄧㄣˇ | xin3 |
| ㄒㄧㄣˋ | xin4 |
| ㄒㄧㄥ | xing1 |
| ㄒㄧㄥˊ | xing2 |
| ㄒㄧㄥˇ | xing3 |
| ㄒㄧㄥˋ | xing4 |
| ㄒㄩㄥ | xiong1 |
| ㄒㄩㄥˊ | xiong2 |
| ㄒㄩㄥˇ | xiong3 |
| ㄒㄩㄥˋ | xiong4 |
| ㄒㄧㄡ | xiu1 |
| ㄒㄧㄡˊ | xiu2 |
| ㄒㄧㄡˇ | xiu3 |
| ㄒㄧㄡˋ | xiu4 |
| ㄒㄩ | xu1 |
| ㄒㄩˊ | xu2 |
| ㄒㄩˇ | xu3 |
| ㄒㄩˋ | xu4 |
| ㄒㄩㄢ | xuan1 |
| ㄒㄩㄢˊ | xuan2 |
| ㄒㄩㄢˇ | xuan3 |
| ㄒㄩㄢˋ | xuan4 |
| ㄒㄩㄝ | xue1 |
| ㄒㄩㄝˊ | xue2 |
| ㄒㄩㄝˇ | xue3 |
| ㄒㄩㄝˋ | xue4 |
| ㄒㄩㄣ | xun1 |
| ㄒㄩㄣˊ | xun2 |
| ㄒㄩㄣˋ | xun4 |
| ㄧㄚ | ya1 |
| ㄧㄚˊ | ya2 |
| ㄧㄚˇ | ya3 |
| ㄧㄚˋ | ya4 |
| ˙ㄧㄚ | ya5 |
| ㄧㄞˊ | yai2 |
| ㄧㄢ | yan1 |
| ㄧㄢˊ | yan2 |
| ㄧㄢˇ | yan3 |
| ㄧㄢˋ | yan4 |
| ㄧㄤ | yang1 |
| ㄧㄤˊ | yang2 |
| ㄧㄤˇ | yang3 |
| ㄧㄤˋ | yang4 |
| ㄧㄠ | yao1 |
| ㄧㄠˊ | yao2 |
| ㄧㄠˇ | yao3 |
| ㄧㄠˋ | yao4 |
| ㄧㄝ | ye1 |
| ㄧㄝˊ | ye2 |
| ㄧㄝˇ | ye3 |
| ㄧㄝˋ | ye4 |
| ˙ㄧㄝ | ye5 |
| ㄧ | yi1 |
| ㄧˊ | yi2 |
| ㄧˇ | yi3 |
| ㄧˋ | yi4 |
| ㄧㄣ | yin1 |
| ㄧㄣˊ | yin2 |
| ㄧㄣˇ | yin3 |
| ㄧㄣˋ | yin4 |
| ㄧㄥ | ying1 |
| ㄧㄥˊ | ying2 |
| ㄧㄥˇ | ying3 |
| ㄧㄥˋ | ying4 |
| ㄧㄛ | yo1 |
| ˙ㄧㄛ | yo5 |
| ㄩㄥ | yong1 |
| ㄩㄥˊ | yong2 |
| ㄩㄥˇ | yong3 |
| ㄩㄥˋ | yong4 |
| ㄧㄡ | you1 |
| ㄧㄡˊ | you2 |
| ㄧㄡˇ | you3 |
| ㄧㄡˋ | you4 |
| ㄩ | yu1 |
| ㄩˊ | yu2 |
| ㄩˇ | yu3 |
| ㄩˋ | yu4 |
| ㄩㄢ | yuan1 |
| ㄩㄢˊ | yuan2 |
| ㄩㄢˇ | yuan3 |
| ㄩㄢˋ | yuan4 |
| ㄩㄝ | yue1 |
| ㄩㄝˇ | yue3 |
| ㄩㄝˋ | yue4 |
| ㄩㄣ | yun1 |
| ㄩㄣˊ | yun2 |
| ㄩㄣˇ | yun3 |
| ㄩㄣˋ | yun4 |
| ㄗㄚ | za1 |
| ㄗㄚˊ | za2 |
| ㄗㄚˇ | za3 |
| ㄗㄞ | zai1 |
| ㄗㄞˇ | zai3 |
| ㄗㄞˋ | zai4 |
| ㄗㄢ | zan1 |
| ㄗㄢˊ | zan2 |
| ㄗㄢˇ | zan3 |
| ㄗㄢˋ | zan4 |
| ㄗㄤ | zang1 |
| ㄗㄤˇ | zang3 |
| ㄗㄤˋ | zang4 |
| ㄗㄠ | zao1 |
| ㄗㄠˊ | zao2 |
| ㄗㄠˇ | zao3 |
| ㄗㄠˋ | zao4 |
| ㄗㄜˊ | ze2 |
| ㄗㄜˇ | ze3 |
| ㄗㄜˋ | ze4 |
| ㄗㄟˊ | zei2 |
| ㄗㄣ | zen1 |
| ㄗㄣˇ | zen3 |
| ㄗㄣˋ | zen4 |
| ㄗㄥ | zeng1 |
| ㄗㄥˇ | zeng3 |
| ㄗㄥˋ | zeng4 |
| ㄓㄚ | zha1 |
| ㄓㄚˊ | zha2 |
| ㄓㄚˇ | zha3 |
| ㄓㄚˋ | zha4 |
| ㄓㄞ | zhai1 |
| ㄓㄞˊ | zhai2 |
| ㄓㄞˇ | zhai3 |
| ㄓㄞˋ | zhai4 |
| ㄓㄢ | zhan1 |
| ㄓㄢˇ | zhan3 |
| ㄓㄢˋ | zhan4 |
| ㄓㄤ | zhang1 |
| ㄓㄤˇ | zhang3 |
| ㄓㄤˋ | zhang4 |
| ㄓㄠ | zhao1 |
| ㄓㄠˊ | zhao2 |
| ㄓㄠˇ | zhao3 |
| ㄓㄠˋ | zhao4 |
| ㄓㄜ | zhe1 |
| ㄓㄜˊ | zhe2 |
| ㄓㄜˇ | zhe3 |
| ㄓㄜˋ | zhe4 |
| ˙ㄓㄜ | zhe5 |
| ㄓㄟˋ | zhei4 |
| ㄓㄣ | zhen1 |
| ㄓㄣˊ | zhen2 |
| ㄓㄣˇ | zhen3 |
| ㄓㄣˋ | zhen4 |
| ㄓㄥ | zheng1 |
| ㄓㄥˇ | zheng3 |
| ㄓㄥˋ | zheng4 |
| ㄓ | zhi1 |
| ㄓˊ | zhi2 |
| ㄓˇ | zhi3 |
| ㄓˋ | zhi4 |
| ㄓㄨㄥ | zhong1 |
| ㄓㄨㄥˇ | zhong3 |
| ㄓㄨㄥˋ | zhong4 |
| ㄓㄡ | zhou1 |
| ㄓㄡˊ | zhou2 |
| ㄓㄡˇ | zhou3 |
| ㄓㄡˋ | zhou4 |
| ㄓㄨ | zhu1 |
| ㄓㄨˊ | zhu2 |
| ㄓㄨˇ | zhu3 |
| ㄓㄨˋ | zhu4 |
| ㄓㄨㄚ | zhua1 |
| ㄓㄨㄚˇ | zhua3 |
| ㄓㄨㄞ | zhuai1 |
| ㄓㄨㄞˇ | zhuai3 |
| ㄓㄨㄞˋ | zhuai4 |
| ㄓㄨㄢ | zhuan1 |
| ㄓㄨㄢˇ | zhuan3 |
| ㄓㄨㄢˋ | zhuan4 |
| ㄓㄨㄤ | zhuang1 |
| ㄓㄨㄤˇ | zhuang3 |
| ㄓㄨㄤˋ | zhuang4 |
| ㄓㄨㄟ | zhui1 |
| ㄓㄨㄟˇ | zhui3 |
| ㄓㄨㄟˋ | zhui4 |
| ㄓㄨㄣ | zhun1 |
| ㄓㄨㄣˇ | zhun3 |
| ㄓㄨㄣˋ | zhun4 |
| ㄓㄨㄛ | zhuo1 |
| ㄓㄨㄛˊ | zhuo2 |
| ㄓㄨㄛˋ | zhuo4 |
| ㄗ | zi1 |
| ㄗˊ | zi2 |
| ㄗˇ | zi3 |
| ㄗˋ | zi4 |
| ˙ㄗ | zi5 |
| ㄗㄨㄥ | zong1 |
| ㄗㄨㄥˇ | zong3 |
| ㄗㄨㄥˋ | zong4 |
| ㄗㄡ | zou1 |
| ㄗㄡˇ | zou3 |
| ㄗㄡˋ | zou4 |
| ㄗㄨ | zu1 |
| ㄗㄨˊ | zu2 |
| ㄗㄨˇ | zu3 |
| ㄗㄨˋ | zu4 |
| ㄗㄨㄢ | zuan1 |
| ㄗㄨㄢˇ | zuan3 |
| ㄗㄨㄢˋ | zuan4 |
| ㄗㄨㄟ | zui1 |
| ㄗㄨㄟˇ | zui3 |
| ㄗㄨㄟˋ | zui4 |
| ㄗㄨㄣ | zun1 |
| ㄗㄨㄣˇ | zun3 |
| ㄗㄨㄣˋ | zun4 |
| ㄗㄨㄛ | zuo1 |
| ㄗㄨㄛˊ | zuo2 |
| ㄗㄨㄛˇ | zuo3 |
| ㄗㄨㄛˋ | zuo4 |
| ˙ㄗㄨㄛ | zuo5 |

</details>
