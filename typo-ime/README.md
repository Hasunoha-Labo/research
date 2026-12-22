# Typo IME · Japanese input on iPhone

English · [日本語](README.ja.md) · [All projects](../README.md)

Typo IME combines key positions, romaji spelling rules and a Japanese dictionary to suggest what someone meant to type. Decoding runs on the phone. We want to reduce retyping while avoiding unwanted changes to correct input.

For example, the first candidate for `yoroshikuonehaidmaus` can be `よろしくおねがいします`. We score the Japanese reading. A candidate written with different kanji may have the same reading.

## Recalculate the development metrics

Run this command from the repository root with Python 3.

```sh
python3 typo-ime/check.py
```

[check.py](check.py) reads [counts.csv](counts.csv) and verifies the totals by error count. For 113 sentences, the development set has three clean inputs and six synthetic typos per sentence.

| Injected errors | Inputs | Intended reading first | In first three |
| --- | ---: | ---: | ---: |
| 1 | 226 | 164 | 209 |
| 2 | 226 | 139 | 170 |
| 3 | 226 | 105 | 142 |
| All typos | 678 | 408 (60.2%) | 521 (76.8%) |

The keyboard applied automatic corrections to 0 of 339 clean inputs. The first candidate is what the decoder commits after it decides whether to correct. Its match rate is different from the accuracy of automatic corrections alone.

## How to read the data

At revision `4e558da`, we joined the development rows of `eval/data/synthetic.jsonl` to the final outputs in `eval/parity/python-dev.jsonl` by ID. We counted the first match for each intended reading. Each row in the CSV groups inputs by the number of injected errors, the matching rank (1–8, or 0 for absent) and whether the keyboard corrected the input (1 for yes). The last column gives the group size.

The script checks the recorded outputs in aggregate. It does not run the decoder. These measurements describe a synthetic development set. We have yet to test how well the keyboard supports people with limited hand mobility. The sample includes no individual keystrokes or dictionary files.
