# commit-sage

**AI-powered git commit message generator CLI** — generate Conventional Commit messages from your staged diff, using your own API key.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)

## Features

- 🤖 Generates Conventional Commit messages from staged git diffs via AI (OpenAI / Gemini backends)
- 🔑 BYOK — bring your own API key, no middleman, no data collection
- 🆓 Zero-subscription — free and open-source, no paywall, no vendor lock-in
- 💻 Local diff processing — your code never touches a third-party server except your chosen AI provider
- ⚡ CLI-first — fits directly into your existing git workflow

## Installation

```bash
git clone https://github.com/monobuildstudio/commit-sage.git
cd commit-sage
pip install -r requirements.txt
```

## Usage

```bash
git add .
commit-sage generate
```

## License

MIT
