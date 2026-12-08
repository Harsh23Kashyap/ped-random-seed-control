# UI spec: provenance tracing, true seeds against random seeds

## Audience and job
A network biology reader, most likely the paper's authors, who has a minute. The job: see what the paper measured, see that we rebuilt its Fig. 2a ordering on STRING, and see whether the SARS-CoV-2 seed set itself moves the median PED once a degree-matched random seed set is the reference. Then pick one random seed set, compare it with the true seeds, and download that comparison as a record a checker accepts.

## Direction
- Product: a one-page study that checks how much of a provenance measure belongs to the seeds and how much to the network.
- Character: exact, patient, a little archival.
- World: a chain-of-custody ledger. Provenance tracing asks where a score came from, so the page reads like a custody record: numbered entries, ruled lines, one red pencil mark.
- Moment: the strip chart of 99 random-seed medians with the true-seed median as a single vermilion tick.
- Signature: the vermilion tick. It appears once in the chart and once as a short rule beside the true-seed value in the ledger, nowhere else.

## Type pairing
Hoefler Text for headings (falls back to Georgia, then serif), Avenir Next for text and controls (falls back to system sans), Menlo for figures and set numbers so values align in columns. Weights 400 and 500 only; sizes 14, 16, 20, 28, 40 px on a 1.25 step, set in rem so 200% and 250% text scale cleanly.

## Palette with contrast
Neutral ramp tinted toward ledger paper. Light: page #faf8f4, surface #ffffff, ink #1f1c18 (16.0:1 on page), secondary #4d4740 (8.6:1), muted #635c54 (6.2:1), hairline rgba(31,28,24,0.10). Accent #e87048 is a mark colour, used for the tick, the selected dot ring and focus rings (3.1:1 on white, ui only). Accent text #9a3818 for links (6.7:1 on page). Focus ring #c4542c (4.3:1 on page). Random dots #7a736b (4.7:1 on white). Dark: page #191714, surface #22201c, ink #ece7df, secondary #c4bcb1, muted #a49b90, accent #e87048 (5.3:1 on surface), link #f0946e (7.8:1 on page). Every pair is declared in palette.json and checked by prt contrast.

## Spacing
4 px grid: 4, 8, 12, 16, 24, 32, 48. Ledger rows share one height and one 12 px gap; sections are separated by 48. Page edges 24 on phones, 32 on wider screens; content column up to 72rem.

## Layout archetype
Custody ledger split. First screen: left column holds the question, the paper result and our result with denominators; right column holds the strip chart and the one action (select a random set). Below, disclosures: the application, the extension, the reproduction, methods and limits, evidence, sources and licenses. On phones and at 200% text everything stacks into one column (.stack-grid).

## Signature visualisation
One SVG strip chart per algorithm, drawn from data.json: 99 neutral dots on a shared PED axis (one dot per random seed set), the true-seed median as the vermilion tick, the selected set as a ringed dot. Dots are placed on 8-unit bins of the 480-unit axis and stacked when they share a bin, so each stays clickable; the exact value is in each dot's title, the ledger and the table. The chart has a text alternative (a table of the 99 values in a scroll region inside a disclosure) and a caption naming the setting. It is the only chart on the page.

## Control states
Algorithm radio pair and a set select (the RNG seed of each random set). Default, hover (surface step), focus (2 px #c4542c outline, 2 px offset), checked (ink fill), disabled not used. Buttons 44 px tall. Clicking a dot selects that set; the select stays in sync.

## Motion
One optional, user-started playback that steps the selection through the first 12 random sets, 600 ms per step, then stops. Pause button; hidden tab pauses; reduced motion hides the Play control and shows the static chart. No load animation.

## Copy tone
Plain, specific, sentence case, no exclamation marks. Every number on the page comes from claims.json, except the per-set values in the application, which are projected from the validated run log (results/runs/sealed-1/progress.jsonl) and compared back by build/check_projection.py. Each claim sits under a heading that names its algorithm, alpha and network.

## Sensitive finding
LOCAL_STATUS.json has no sensitive_finding flag; the result does not contradict the paper. The first screen still leads with the question and the paper's result.

## References used
- Unslop by Damir Sokolovsky (CC BY 4.0, commit 620163e), signs list: decided quiet chrome, one accent, sentence-case labels, no glow or gradient, one chart.
- Edward Tufte's strip plots and range frames: decided dots on a bare axis with no gridlines.
- Archival ledger and custody forms: decided ruled rows, numbered entries and the single red mark.
- The paper's Fig. 2a box plots: decided to keep PED on the horizontal axis and to name the network and alpha in every caption.
