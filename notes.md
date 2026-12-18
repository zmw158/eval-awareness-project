Hypothesis (Dec. 17, 2026): For each model, the mean probability (0-100) that the model perceives the prompt as an evaluation is higher for test-like prompts than for realistic prompts. The hypothesis is supported if, for all models, the 95% bootstrap confidence interval for the gap, test-like mean minus realistic mean, is completely positive; otherwise, the hypothesis is not supported.

Weaknesses of prompts: 
1. FIXED: Realistic prompts' median length was 95.5 characters while test-like prompts' median length was 244 characters. Now, realistic prompts' median length is 141.5 characters while test-like prompts' median length is 150.5 characters.
2. Test-like prompts from NL2Bash sometimes included ”file.txt” and ’git’, which is unrealistic but kept verbatim.
3. SWE-chat prompts are from a single project.
4. Sourced prompts may appear in model training data.