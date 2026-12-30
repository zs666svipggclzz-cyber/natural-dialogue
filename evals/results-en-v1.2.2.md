# English conversations about difficult feelings · v1.2.2

The English skill now encourages following a plausible explanation through the details someone gives, while leaving them room to disagree. It keeps the earlier guidance against guessing a person's feelings and offering them as choices.

## What changed in one exchange

A person who had wanted their parents to visit for years was already looking forward to their departure. Both replies explored what it might feel like to show their parents the life they had built, then find themselves slipping back into an old role at home.

The earlier answer asked what they would feel relieved to do again, immediately suggested three answers and explained the significance of the choices. The new answer ended with a question.

> What do you imagine you'll finally be able to stop doing?

Both reviewers preferred the new reply. In a separate conversation about a job the speaker had declined, both reviewers still gave the new answer one penalty point. Codex flagged a leading question that suggested the speaker was reluctant to admit something. Gemini found the separate opening and closing questions redundant.

## Four separate trials

Each candidate added one paragraph to the corresponding v1.2.1 text. The Chinese baseline was unchanged from v1.2.0. Each trial used six new prompts, two repeat pairs and two controls. The 80 replies came from separate read-only sessions using GPT-6.3 Astra at low effort. One timed-out request was rerun to fill the missing baseline reply for the English museum label control. Two AI reviewers, Codex and Gemini 4 Neon High, rated each pair independently with version labels hidden and the order reversed between reviewers. They had participated in earlier design discussions.

Each reply received 0 for no apparent template, 1 for a local lapse or 2 for a pattern that affected the whole reply. Lower scores won. Counts below are candidate wins, ties and losses on the six primary prompts.

| Trial | Codex | Gemini | Shared wins |
|---|---:|---:|---:|
| Chinese reminiscence | 1 / 4 / 1 | 1 / 5 / 0 | 0 |
| Chinese emotional discussion | 3 / 3 / 0 | 2 / 2 / 2 | 2 |
| English reminiscence | 2 / 4 / 0 | 1 / 4 / 1 | 0 |
| English emotional discussion | 5 / 1 / 0 | 3 / 3 / 0 | 3 |

We set the decision rule before generating replies. Each reviewer had to record more wins than losses and fewer penalties, with at least two shared wins. Repeat penalties could not rise in aggregate or include a shared loss. We checked for new substantive failures, including loss of depth and missed instructions.

Only the English emotional discussion change passed. Primary penalties fell from 8 to 2 for Codex and from 5 to 1 for Gemini. Repeat penalties totaled 3 before and 1 after. Both controls tied for both reviewers. The results describe this small set of synthetic conversations. They do not measure human preferences or long conversations.
