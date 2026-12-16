# Cantonese dictionary reading inconsistencies and audio gaps

Checked on 2026-10-14 against `cccanto-webdist.txt` (CC-Canto version 2017-02-02).

Dictionary excerpts are from [CC-Canto](https://cccanto.org/), copyright 2015–17 Pleco Inc., distributed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Dictionary-derived excerpts in this report and the accompanying coverage JSON retain that license; the audio has its separate license.

The proposed replacements below are notes for downstream dictionary maintainers, not edits or playback aliases. This repository applies no dictionary corrections and includes no recordings from other sources to fill gaps. Line numbers refer to the inspected dictionary version.

## Proposed replacements using existing Jyut.net audio

All replacement syllables below are present in the inspected Jyut.net audio inventory (Git tree `4f4204b03a3694cb4451ffeda064bc1e6c71629f`). Confidence describes the suggested spelling correction, not an auditory assessment of the recording.

| Current syllable | Original dictionary entry and reading | Meaning | Proposed replacement | Assessment and evidence |
| --- | --- | --- | --- | --- |
| `la1` | 啦 `{la1}` — line 26591 | Sentence-final particle; dictionary gloss: now/for now | `laa1` | High confidence on the vowel spelling. [Words.hk](https://words.hk/zidin/啦) gives `laa1`; the precise sense should also be reviewed. |
| `wa2` | 𢱑子 `{wa2 zi2}` — line 23782 | Pebble game | `waa2 zi2` | High confidence: the [LSHK table](https://github.com/lshk-org/jyutping-table) gives `waa2` for 𢱑. |
| `seo4` | 瀡滑梯 `{seo4 waat6 tai1}` — line 11879 | Playground slide | `soe4 waat6 tai1` | High confidence: transposed vowel spelling. [Words.hk](https://words.hk/zidin/瀡) explicitly gives `soe4` in 瀡滑梯. |
| `seo6` | 叨叨絮絮 `{dou1 dou1 seo6 seoi6}` — line 3349 | Nag; talk endlessly | `dou1 dou1 seoi6 seoi6` | High confidence that `seo6` is a spelling error. [Jyut.net](https://jyut.net/query?q=絮) supports `seoi6` and `seoi5`; the full word's preferred tonal variant may merit review. |
| `yat6` | 成日 `{seng4 yat6}` — line 7792 | Always | `seng4 jat6` | High confidence: Jyutping uses `j`, not `y`, here. [LSHK table](https://github.com/lshk-org/jyutping-table). |
| `ye5` | 演野 `{jin2 ye5}` — line 11779 | Acting; showing off | `jin2 je5` | High confidence: [CantoDict](https://www.cantonese.sheik.co.uk/dictionary/characters/1085/?full=true) lists the whole expression as `jin2 je5`. |
| `yuk1` | 郁郁 `{yuk1 yuk1}` — line 18401 | Refined with literary talents; intensely fragrant | `juk1 juk1` | High confidence: Jyutping spelling for 郁 is `juk1`. [LSHK table](https://github.com/lshk-org/jyutping-table). |

## Readings requiring an editorial decision

These are not confirmed additional-audio requirements and are not safe automatic replacements.

| Current syllable | Original entry | Meaning | Candidate readings with existing audio | Issue |
| --- | --- | --- | --- | --- |
| `la5` | 啦 `{la5}` — lines 26593, 26596 | Now; doubt/surprise/disapproval | Review `laa1` and the particle's intended tone; `laa5` also exists as an audio file | Vowel spelling likely needs `aa`, but tone 5 was not corroborated for these senses. [Words.hk](https://words.hk/zidin/啦) lists `laa1`. Do not infer linguistic validity from audio-file availability. |
| `om1` | 媕 `{om1}` — line 27339 | Undecided | `am1` | Conflicting references: [漢典](https://zdic.net/hant/媕) lists `om1`, while [Jyut.net's cited dictionaries](https://jyut.net/query?q=媕) principally support `am1`. |
| `moi4` | 氂 / 牦 `{moi4}` — line 29484 | Yak; long hair; tail | `mou4`, `lei4` | Some online references list `moi4`; [Jyut.net](https://jyut.net/query?q=氂) supports other readings. Choose by intended sense and pronunciation policy rather than changing it solely to obtain audio coverage. |

## Additional recordings to investigate

Latin-letter spellings in these headwords do not automatically make them ordinary English loanwords.

| Missing syllable | Original dictionary entries | Meaning | Assessment |
| --- | --- | --- | --- |
| `pet1` | 籮噼 `{lo1 pet1}` — 14568; 籮Ｐｅｔ `{lo1 pet1}` — 24674 | Buttocks | Established colloquial pronunciation; [Words.hk](https://words.hk/zidin/囉噼). |
| `pet6` | 一坺 `{jat1 pet6}` — 89; 濕坺坺 `{sap1 pet6 pet6}` — 11843 | Lump of sticky material; damp/wet | Established colloquial pronunciation; [CantoDict](https://www.cantonese.sheik.co.uk/dictionary/characters/7763/). |
| `nget6` | 老齧齧 `{lou5 nget6 nget6}` — 15254; 老嚙嚙 `{lou5 nget6 nget6}` — 24739 | Very old; tough/over-mature food | Attested word-specific colloquial variant; [CantoDict](https://www.cantonese.sheik.co.uk/dictionary/characters/老/?full=true). Do not silently replace with `ngit6`. |
| `bet6` | 淋ｂａｔｂａｔ `{nam4 bet6 bet6}` — 24239 | Soft and mushy; meek | Attested expressive syllable; [Words.hk-derived entry](https://jyutdictionary.com/dictionary/entry/腍癟癟). |
| `tet6` | 扁ｐａｔｐａｔ `{bin2 tet6 tet6}` — 23588 | Very flat | Attested expressive syllable despite confusing headword spelling; compare 扁撻撻 in this [linguistic study](https://www.researchgate.net/publication/386334488_Variation_in_Cantonese_Acceptability_Judgements_due_to_Language_Contact_An_Investigation_of_Word_Order_Preferences_in_the_Resultative_Construction). |

## Excluded under the user's requested scope

English loanword/letter-name cases: `ben1`, `es1`, `jon1`, `plen1`, `pot1`, `wen1`, `p5`, `w5`, `r5`, `wet1`; also `yo1` in 嗨喲 (“hey yo”). These remain literal gaps in the uncorrected source, but are not additional-recording priorities for this project.

The earlier audit also identified 24 entries with unresolved notation, including missing tone numbers and English fragments. These are separate from the numbered-syllable spelling replacements above. See [the full coverage report](cccanto-jyutnet-coverage.json) for details.

## Search results for additional recordings

Checked on 2026-10-14. Verified coverage is based on actual repository audio records, not merely dictionary entries or a TTS engine's advertised language support.

| Syllable | Dataset / voice | Verified availability | Audio license and qualification |
| --- | --- | --- | --- |
| `pet1` | [Ekho Cantonese voice by Cameron Wong](https://github.com/hgneng/ekho/tree/master/ekho-data) | Present: symbol code 3815 has a nonempty recording in the packed `jyutping.voice` data. | [Voice-specific GPL v2 notice](https://github.com/hgneng/ekho/blob/master/ekho-data/jyutping/COPYING-cantonese-wong). Audio is 16 kHz, GSM-encoded; quality has not been auditioned. |
| `pet6` | [Ekho Cantonese voice by Cameron Wong](https://github.com/hgneng/ekho/tree/master/ekho-data) | Present: symbol code 3820 has a nonempty recording in the packed voice data. | Same voice-specific GPL v2 notice and format as above. |
| `pet6` | [Words.hk app female syllable set](https://github.com/AlienKevin/wordshk_app/blob/master/assets/jyutping_female/pet6.mp3) | An individual MP3 exists. | Audio-specific reuse permission was not established. The app's MIT software license is not treated as an audio license; the README separately discusses dictionary rights. Candidate only. |
| `nget6` | No exact reusable recording verified in this search | Absent from Ekho's syllable mapping and the inspected Words.hk app audio inventory. | This is not proof that no recording exists elsewhere. |
| `bet6` | No exact reusable recording verified in this search | Absent from Ekho's syllable mapping and the inspected Words.hk app audio inventory. | Same limitation. |
| `tet6` | No exact reusable recording verified in this search | Absent from Ekho's syllable mapping and the inspected Words.hk app audio inventory. | Same limitation. |

Ekho was inspected at Git tree `c7b8ef6091dc882bf580c627153727381980d908`. Relevant source files are [the audio index](https://github.com/hgneng/ekho/blob/master/ekho-data/jyutping.index), [the packed audio](https://github.com/hgneng/ekho/blob/master/ekho-data/jyutping.voice), [the syllable-code map](https://github.com/hgneng/ekho/blob/master/src/zhy_symbol_map.cpp), and [the index reader](https://github.com/hgneng/ekho/blob/master/src/ekho_dict.cpp). The two recordings require extraction from the packed voice; they are not separate WAVs in the repository.

Other sources checked: Jyut.net (the established gaps remain), Words.hk's public licensing page and speech-dataset card, Wikimedia/Lingua Libre, CantoDict's archive, Open Cantonese pronunciation materials, and Chinese-Lessons downloads. Wikimedia's public API rejected requests in this environment, and the speech-dataset filtering endpoint rejected the targeted query, so those searches did not establish presence or absence. No audio was copied into the project's production dataset.

Keep the three remaining gaps (`nget6`, `bet6`, `tet6`) on the recording/sourcing list. An exact recorded pronunciation and an explicit audio reuse license are both required before marking a gap covered.
