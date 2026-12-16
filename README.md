# Economics in Action — teacher setup

Open index.html in Chrome or Edge for an offline preview. The initial edition is dated 16 December 2026; sources are linked. Sliders are hypothetical, not live predictions. No student accounts needed.

## Publish once on GitHub Pages
1. Create a GitHub account and a **public** repository named economics-in-action. Extract this ZIP. Upload the extracted files, including the hidden `.github/workflows` folder (GitHub Desktop or git is the easiest way to preserve the folder). Use the main branch.
2. In repository Settings > Pages, choose GitHub Actions as the source. In Actions, select Publish website and Run workflow. The deployment will provide your permanent address, normally https://YOUR-USERNAME.github.io/economics-in-action/ . Check the school network permits access before posting to Google Classroom.
3. For automatic updates, create an OpenAI API key at https://platform.openai.com/api-keys and configure API billing/limits. API charges are separate from ChatGPT subscriptions. In GitHub repository Settings > Secrets and variables > Actions > New repository secret, add OPENAI_API_KEY. Never put the key in a public file or student-facing page. Optional repository variable OPENAI_MODEL can select a web-search-capable Responses API model (default gpt-5).
4. In Actions, run Weekly economics update manually to test it. It is scheduled for Monday 8 am Sydney (UTC schedule switches with daylight saving; GitHub may delay jobs). It uses web search, validates the report structure, archives prior editions, commits the updated HTML and deploys. No need to distribute a new link. If it fails, the old edition stays available. Check Actions logs; scheduled jobs on inactive public repositories may be disabled by GitHub.
5. Review the linked primary sources before using newly generated figures in class. Automated generation and structure checks do not guarantee factual accuracy. The initial seed includes a carried-forward confidence figure explicitly labelled unverified. Missing comparisons are not fabricated.

The existing ChatGPT weekly task is independent; this package does not change it. No hosting account or API credentials were connected, so publishing and scheduled runs have not been activated or tested against the live API. You can publish without an API key and update the embedded JSON manually if desired.
