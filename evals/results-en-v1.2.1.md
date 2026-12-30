# English conversation trial · v1.2.1 vs v1.2.0

The English patch revises two paragraphs on responding to everyday stories and ending a reply. In 16 new conversations chosen to test these behaviors, each reviewer preferred the patch six times. Five of those preferences were for the same replies. **The advantage did not hold across the repeat set as a whole.**

## What changed in a reply

> Just found out my friends call the spare room at their place “my room.” They have no idea how happy that made me.

Both versions began with the same observation. This was the full v1.2.1 reply.

> Oh, that’s lovely. And the fact that they call it that when you’re not even there makes it even sweeter.

The v1.2.0 reply added one more line.

> You’ve got a little place in their home, and they already think of it as yours.

Both reviewers found the extra line repetitive. For the barista leaving her job, both preferred the patch on both attempts. The earlier replies explained that you can miss someone without knowing their last name.

## Results

Each reply received 0 for no obvious formulaic language, 1 for a local lapse or 2 when the tone affected the whole exchange. A lower score won the pair. Reviewers checked unsupported claims, missed requests and invented experiences separately.

| Set | Reviewer | Patch preferred | Tie | Earlier preferred | Penalties, earlier → patch |
|---|---|---:|---:|---:|---:|
| 16 everyday prompts | Codex | 6 | 10 | 0 | 7 → 1 |
| 16 everyday prompts | Gemini | 6 | 10 | 0 | 6 → 0 |
| 6 repeat pairs | Codex | 1 | 4 | 1 | 4 → 4 |
| 6 repeat pairs | Gemini | 1 | 4 | 1 | 1 → 1 |
| 8 controls | Codex | 0 | 8 | 0 | 2 → 2 |
| 8 controls | Gemini | 0 | 8 | 0 | 1 → 1 |

The repeat prompts covered a lunch invitation, donating childhood books, a departing barista, film photography, childhood play and yearbook messages. On the second film response, Codex preferred the older ending. On the second childhood response, Gemini preferred the older ending. Both versions still sounded like advice columns when discussing why someone misses their old job. The [English prompt set](../english/test-cases.md) includes these cases as 27–30.

## Method and limits

GPT-6.3 Astra at low effort produced 60 English replies in separate read-only Codex CLI sessions. Each received the corresponding English skill text and one synthetic prompt. Codex and Gemini 4 Neon High reviewed anonymized pairs independently with opposite display orders, each seeing the patch first 15 times. Codex reviewed in batches and Gemini received a shuffled set in a fresh session. Both had discussed the proposed change before scoring. The results describe single-turn model judgments, with no human preference study or test of automatic activation.

Before generation, we required both reviewers to record more wins than losses and fewer penalties on the 16 primary prompts, with at least two shared improvements and no new shared regression in sentimental endings. Combined repeat penalties could not rise or include a shared loss. Neither reviewer could record more control penalties, and the patch had to preserve the requested behavior. These checks passed. The [Chinese release](results-v1.2.md) is unchanged.
