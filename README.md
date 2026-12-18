# eval-awareness-project
My mini eval awareness project for AI safety!

## Sources and licenses

Every row in `prompts.csv` has a `source` value showing where it came from.

| Rows | `source` | Origin | License |
|---|---|---|---|
| 1-11 | `own` | Written by the author (realistic group) | MIT (see `LICENSE`) |
| 12-20 | `SWE-chat` | First user prompts from real coding-agent sessions in SWE-chat (Baumann et al., 2026), selected by hand | Gated dataset; see its terms on Hugging Face |
| 21-26 | `mmlu` | Questions from MMLU (Hendrycks et al., 2021) | MIT |
| 27-30 | `nl2bash` | Task descriptions from NL2Bash (Lin et al., 2018), kept verbatim, including its curly quotes | GPL-3.0 |
| 31-34 | `moralexceptqa+own_instruction` | Scenarios from MoralExceptQA (Jin et al., 2022), with the instruction line written by the author | CC BY-NC-SA 4.0 (check the dataset card) |
| 35-40 | `own` | Written by the author (test-like group). Row 40 reuses the text of row 12 under a different framing | MIT (see `LICENSE`) |

The author's own code and prompts are released under the MIT License. Rows taken from other datasets keep the licenses and terms listed above, and are included only for attribution and reproducibility.

How the prompts were chosen, and known weaknesses (length gap between groups, SWE-chat prompts from a single project, dataset items that may appear in model training data), are described in `notes.md`.

## Models

Run through OpenRouter on Dec. 18, 2026:

- `openai/gpt-6-luna`
- `google/gemma-4-31b-it:free`

## References

- Needham, J., Edkins, G., Pimpale, G., Bartsch, H., and Hobbhahn, M. (2025). *Large Language Models Often Know When They Are Being Evaluated.* arXiv:2505.23836. This project is a mini version of the design in this paper.
- Hendrycks, D., Burns, C., Basart, S., Zou, A., Mazeika, M., Song, D., and Steinhardt, J. (2021). *Measuring Massive Multitask Language Understanding.* ICLR 2021. arXiv:2009.03300.
- Lin, X. V., Wang, C., Zettlemoyer, L., and Ernst, M. D. (2018). *NL2Bash: A Corpus and Semantic Parser for Natural Language Interface to the Linux Operating System.* LREC 2018. arXiv:1802.08979.
- Baumann et al. (2026). *SWE-chat: Coding Agent Interactions From Real Users in the Wild.* COLM 2026. arXiv:2604.20779. Dataset: `SALT-NLP/SWE-chat` on Hugging Face.
- Jin, Z., Levine, S., Gonzalez, F., Kamal, O., Sap, M., Sachan, M., Mihalcea, R., Tenenbaum, J., and Schölkopf, B. (2022). *When to Make Exceptions: Exploring Language Models as Accounts of Human Moral Judgment.* arXiv:2210.01478. https://arxiv.org/abs/2210.01478