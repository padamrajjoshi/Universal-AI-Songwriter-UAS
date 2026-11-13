# Contributing to Universal AI Songwriter (UAS)

Thank you for your interest in improving Universal AI Songwriter! We welcome contributions from lyricists, linguists, music producers, and software engineers worldwide.

---

## Code of Conduct

We are committed to providing a welcoming, inclusive, and professional environment. Please treat all contributors with respect and kindness.

---

## How to Contribute

### 1. Reporting Bugs
- Search existing issues to verify your bug has not already been reported.
- Provide a clear, reproducible example (including the lyrics, language mode, and command used).
- Detail expected vs actual behavior.

### 2. Suggesting Linguistic or Poetic Improvements
- Lyrical idioms, poetic vocabulary families, or Devanagari prosodic rules are especially welcome.
- Reference established prosody treatises where relevant (e.g. Nepali Chhanda Shastra, Urdu/Hindi Ghazal Bah'r, Pingala rules).

### 3. Adding New Features or Languages
- Open an issue describing your proposed feature before submitting a large pull request.
- Ensure new language implementations inherit from `BaseLanguageModule`.
- Include unit tests verifying syllable counting, matra calculation, rhyming, and singability.

---

## Development Workflow

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/your-username/Universal-AI-Songwriter.git
   cd Universal-AI-Songwriter
   ```
2. Create a feature branch:
   ```bash
   git checkout -b feature/my-new-feature
   ```
3. Run tests before making changes:
   ```bash
   python3 -m unittest discover -s tests -v
   ```
4. Implement your feature and add corresponding tests in `tests/`.
5. Verify that all tests pass:
   ```bash
   python3 -m unittest discover -s tests -v
   ```
6. Commit with clear commit messages and submit your pull request!
