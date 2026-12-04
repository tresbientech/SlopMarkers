<img src=".github/icon.png" alt="" width="128">

# SlopMarkers

The SlopMarkers lists are sets of rules that flag the writing biais of LLM-generated text. 
I want to consolidate this list for everyone to reuse.

Anyone can report a tell or send a fix. They use the syntax of
the filter lists of ad blockers, I thought it was a fitting format. 
The [SkinSuit](https://github.com/tresbientech/skinsuit) skill uses the lists in its hook and
its checker.

A tool reads the lists from a release. Each release is an archive with the
folder `markers/`, one file per family and language, and its version is a date
such as `2026.12.03`:

```sh
gh release download --repo tresbientech/SlopMarkers --pattern 'slopmarkers-*.tar.gz'
```

Each list has the description of its tell, a fix for the writer, and example
sentences that it must and must not match. [FORMAT.md](FORMAT.md) has the
syntax of a list and how to match its entries.

## The groups

Each family belongs to a group. The families of a group do the same thing to a
text and take the same fix, so that a tool can report its hits by family or by
group. Each list has the id of its group and the fix of that group.

| Group | What its tells do | Families |
|---|---|---|
| `stock-words` | Words and fixed phrases that models write far more often than people do. | `banned-vocab` |
| `inflated-claims` | Words that raise the importance of a subject with no fact behind them. | `marketing`, `inflated-significance`, `copula-substitute` |
| `vague-claims` | A statement with no source, relation or number that a reader can check. | `vague-attribution`, `vague-connection`, `vague-quantifier`, `x-means-y` |
| `false-contrast` | A denial of a claim that nobody made, set up before the real claim. | `negative-parallelism`, `straw-argument`, `corrective-hedge` |
| `staged-emphasis` | A sentence that announces a point, or that repeats it for effect. | `dramatic-reveal`, `cleft-emphasis`, `one-line-closer` |
| `tail-comment` | A clause at the end of a sentence that comments on the fact before it. | `trailing-ing-analysis`, `trailing-participle` |
| `chat-residue` | Text for the person in the chat, left in the document. | `chat-leftover` |
| `surface-marks` | Punctuation and markup that models write far more often than people do. | `em-dash` |

## The lists

| Family | Group | The tell | Lists |
|---|---|---|---|
| `banned-vocab` | `stock-words` | Words that models write far more often than people do, such as delve, robust and seamless. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/banned-vocab.txt), [fr](https://github.com/tresbientech/SlopMarkers/blob/main/markers/fr/banned-vocab.txt) |
| `chat-leftover` | `chat-residue` | A remark to the person in the chat, such as "Great question" or "I hope this helps", left in the text. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/chat-leftover.txt) |
| `cleft-emphasis` | `staged-emphasis` | A sentence split to stage its point: "Speed is what users want" in place of "Users want speed". | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/cleft-emphasis.txt) |
| `copula-substitute` | `inflated-claims` | A long verb such as "serves as" or "stands as" in place of is or has. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/copula-substitute.txt), [fr](https://github.com/tresbientech/SlopMarkers/blob/main/markers/fr/copula-substitute.txt) |
| `corrective-hedge` | `false-contrast` | Advice on how to read the evidence, such as "does not by itself prove", in place of what the evidence shows. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/corrective-hedge.txt) |
| `dramatic-reveal` | `staged-emphasis` | A setup that announces a point before making it, such as "Here's the thing". | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/dramatic-reveal.txt), [fr](https://github.com/tresbientech/SlopMarkers/blob/main/markers/fr/dramatic-reveal.txt) |
| `em-dash` | `surface-marks` | The em dash, which models write far more often than people do in plain text. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/em-dash.txt), [fr](https://github.com/tresbientech/SlopMarkers/blob/main/markers/fr/em-dash.txt) |
| `inflated-significance` | `inflated-claims` | A claim that something shaped, marked or underscored a larger story, with no fact behind it. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/inflated-significance.txt) |
| `marketing` | `inflated-claims` | Promotional words such as world-class, frictionless and empower. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/marketing.txt), [fr](https://github.com/tresbientech/SlopMarkers/blob/main/markers/fr/marketing.txt) |
| `negative-parallelism` | `false-contrast` | A contrast frame such as "not just X but Y", which denies a claim that nobody made. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/negative-parallelism.txt), [fr](https://github.com/tresbientech/SlopMarkers/blob/main/markers/fr/negative-parallelism.txt) |
| `one-line-closer` | `staged-emphasis` | A short line at the end with the point of the text again, such as "In short, it works". | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/one-line-closer.txt) |
| `straw-argument` | `false-contrast` | An objection or an option that nobody raised, set up to be dismissed, such as "To be clear" or "I'm not saying". | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/straw-argument.txt) |
| `trailing-ing-analysis` | `tail-comment` | A clause in -ing at the end of a sentence that comments on it, such as "highlighting its importance". | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/trailing-ing-analysis.txt) |
| `trailing-participle` | `tail-comment` | The French form of `trailing-ing-analysis`: a present participle at the end of a sentence that comments on it, such as "soulignant son importance". | [fr](https://github.com/tresbientech/SlopMarkers/blob/main/markers/fr/trailing-participle.txt) |
| `vague-attribution` | `vague-claims` | A claim credited to unnamed experts, observers or reports. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/vague-attribution.txt) |
| `vague-connection` | `vague-claims` | A relation left vague, such as "associated with", in place of the verb of the relation. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/vague-connection.txt) |
| `vague-quantifier` | `vague-claims` | How much something is worth, such as "does little", in place of what it changes. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/vague-quantifier.txt) |
| `x-means-y` | `vague-claims` | "Means" between a cause and its effect, in place of the link itself: so, because, which causes. | [en](https://github.com/tresbientech/SlopMarkers/blob/main/markers/en/x-means-y.txt), [fr](https://github.com/tresbientech/SlopMarkers/blob/main/markers/fr/x-means-y.txt) |

Report a problem with a list through the [issue forms](https://github.com/tresbientech/SlopMarkers/issues/new/choose).

---

Report a tell that no list matches, or a list that matches text that reads
fine, with the [issue forms](https://github.com/tresbientech/SlopMarkers/issues/new/choose).
A missing tell needs two sentences or more, from different texts.

If your project has its own list of tells, I'd rather merge it here than have
two. I credit your entries with a `! Source:` line, with the name of your
project and its license. The license must be one that GPL-3.0 can include:
MIT, BSD, ISC, Apache-2.0, CC0 or GPL-3.0-or-later. The steps for that, and
for any other change, are in [CONTRIBUTING.md](CONTRIBUTING.md).

The lists are under GPL-3.0-or-later: you can redistribute and modify them
under the GNU General Public License, version 3 or any later version. See
`LICENSE`. An imported entry has the license of its source, in
`markers/LICENSES/`.
