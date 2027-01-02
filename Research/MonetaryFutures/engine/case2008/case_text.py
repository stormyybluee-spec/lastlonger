"""Text helpers for the 2008 case file (plan version 7.0, Phase 1).

  python3 -I case_text.py fcic-text <fcic.pdf> <out.txt>
      Runs pdftotext and restores the report's numbers. The inquiry report's PDF
      stores its old-style figures as private-use characters, so a plain text
      copy loses every number. Mapping found on 27 December 2026 and checked
      against known facts (for example "was up 590%" and "June 2006"):
      U+F643 to U+F64C are the digits 0 to 9, U+F642 is "%", U+F653 is "$",
      U+F64E is the euro sign, U+F6B0 and U+F6B1 are brackets, U+F6BA is a hyphen.

  python3 -I case_text.py fomc-counts <folder of FOMC*.pdf> <out.csv>
      Counts a few words in each FOMC transcript, meeting by meeting.
"""
import csv, glob, os, re, subprocess, sys

def pdf_text(path):
    return subprocess.run(['pdftotext', '-q', '-layout', path, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'ignore')

def fcic_decode(t):
    m = {0xF642: '%', 0xF653: '$', 0xF64E: '\u20ac', 0xF6B0: '[', 0xF6B1: ']', 0xF6BA: '-'}
    for d in range(10):
        m[0xF643 + d] = str(d)
    return t.translate(m)

WORDS = [('subprime', r'sub-?prime'), ('bubble', r'\bbubble'), ('contained', r'\bcontained\b'),
         ('cdo', r'\bcdos?\b|collateralized debt'), ('spillover', r'spill ?over'), ('house_price', r'house prices?|home prices?')]

def main():
    cmd = sys.argv[1]
    if cmd == 'fcic-text':
        open(sys.argv[3], 'w', encoding='utf-8').write(fcic_decode(pdf_text(sys.argv[2])))
    elif cmd == 'fomc-counts':
        rows = []
        for f in sorted(glob.glob(os.path.join(sys.argv[2], 'FOMC*.pdf'))):
            name = os.path.basename(f)[4:-4]
            t = pdf_text(f).lower()
            rows.append([name[:8], name[8:], len(t.split())] + [len(re.findall(p, t)) for _, p in WORDS])
        with open(sys.argv[3], 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh)
            w.writerow(['date', 'kind', 'words'] + [k for k, _ in WORDS])
            w.writerows(rows)
    else:
        raise SystemExit(__doc__)

if __name__ == '__main__':
    main()
