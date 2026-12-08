# Unslop review

Signs list: Unslop by Damir Sokolovsky, CC BY 4.0, commit 620163e (references/signs.md). Screens reviewed as images: qa/screenshots/desktop-home.png and qa/screenshots/phone-text-250.png from the first passing QA run, then qa/screenshots/tablet-text-200.png after the fixes.

## Direction
- Product: a one-page study that checks how much of a provenance measure belongs to the seeds and how much to the network.
- Character: exact, patient, a little archival.
- World: a chain-of-custody ledger with ruled rows.
- Moment: the strip chart of 99 random-seed medians.
- Signature: the vermilion tick for the true seed set, used in the chart and beside the true value in the ledger only.

## Audit by group
- Surfaces and color: no gradients, glows, blobs or glass. One accent, used for the tick and the ledger mark; focus rings use a darker shade. None found.
- Type: headings at weight 500, sentence case, no tracked uppercase. Found: Hoefler Text old-style figures made "0.49" and "1.0" in headings read as small caps next to lining figures in body text. Fixed with lining-nums on headings and summaries.
- Icons: no emoji, no icons. None found.
- Spacing: one ledger row height and gap, 4 px steps. Found: automatic hyphenation split words mid-line in the intro ("pro-tein", "com-parison"). Fixed by turning hyphenation off for body text. Found: "Fig." and "2a" split across lines. Fixed with a non-breaking space.
- Copy: no exclamation marks, no hype words, labels without trailing periods, every difference states what it compares to ("True minus this set"). None found.
- Components: one chart with one highlight colour and muted mono axis labels; no badges or pills. Found: axis labels rendered near 9 px after the SVG scaled down. Fixed by narrowing the viewBox so labels render near 13 px.
- Landing and hero: asymmetric split, one primary action (download) and one secondary (step through). None found.
- Visuals: the only visual is the measured chart. None found.
- Motion: one user-started, finite playback of 12 steps; hidden under reduced motion; pauses on hidden tabs. None found.
- Template look: tinted paper neutrals and a serif heading face chosen for the ledger world, not a default grey page. None found.

## Enlarged text
At 250% on a phone the page stacks into one column; the first QA run caught the heading squeezed by rem-based side padding and the download button overflowing, both fixed (px side padding on phones, wrapping buttons) before the passing run.
