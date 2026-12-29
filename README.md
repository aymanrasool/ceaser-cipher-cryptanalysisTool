# Caesar Cipher Cryptanalysis Tool

Encrypts and decrypts with the Caesar cipher, shows all 26 shifts and letter frequencies.
Educational use only: the Caesar cipher is not secure.

## Dependencies
Python 3.8 or newer with Tkinter. No third-party packages.
Linux only: `sudo apt install python3-tk` if Tkinter is missing.

## Installation and running
1. Install Python from python.org (keep "tcl/tk" selected on Windows).
2. Extract the ZIP and open a terminal in the `SourceCode` folder.
3. Run `python main.py` (use `python3` on Linux/macOS).
4. Run the tests with `python -m unittest -v`.

## Browser app
Open the browser version at https://aymanrasool.github.io/ceaser-cipher-cryptanalysisTool/.
It runs entirely in the browser and does not require Python or an installation. The page is served by GitHub Pages from the `docs/` folder on the `main` branch.

## Sample inputs
| Input | Action | Expected |
|---|---|---|
| `Meet me at the library` | Encrypt, key 3 | `Phhw ph dw wkh oleudub` |
| `Phhw ph dw wkh oleudub` | Try all 26 shifts | Key 3 highlighted |
| `SampleFiles/ciphertext_key7.txt` | Open file, Decrypt, key 7 | Text of `plaintext.txt` |

## Known limitations
- English letters A-Z only. Accented or non-Latin letters are rejected.
- Digits, spaces and punctuation are not encrypted.
- The automatic guess can be wrong for short text (for example `KHOOR` is guessed as key 14, not 3).
