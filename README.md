# File First Look

## What this does

Give the program a file path and it prints the file size, a SHA-256 fingerprint, and a guess based on the first few bytes.

## Why I made it

I am starting to learn about file formats and digital forensics. This is a tiny way to practice reading bytes and using a hash.

## Run it

```bash
python file_first_look.py picture.png
```

It uses only Python 3. The signature check knows a few common formats and may say "Unknown" for others.

## What I am learning

- Reading a file in binary mode
- Hashing a file in chunks
- Comparing bytes with known file signatures

## Limits

A hash can help notice that a file changed after a fingerprint was made. It does not prove where a file came from or who created it. The format guess is only a guess.

## Next idea

Add a few more file signatures and write the results to a text report.