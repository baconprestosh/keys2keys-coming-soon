#!/usr/bin/env python3
"""Copy the Privacy Policy into privacy/index.html.

The policy text is Termly's HTML export. The app keeps it in the frontend repository
(Keys2Keys-Frontend/public/legal/privacy-policy.html); this website shows the same text.
After updating the policy there, run from this folder:

    python3 scripts/update-privacy-policy.py

It replaces everything between the POLICY START and POLICY END lines in
privacy/index.html. Give a different file as the first argument to use that instead.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
PAGE = os.path.join(SITE, 'privacy', 'index.html')
DEFAULT_POLICY = os.path.join(SITE, '..', 'Keys2Keys-Frontend', 'public', 'legal', 'privacy-policy.html')

START = '<!-- POLICY START: replaced by scripts/update-privacy-policy.py; don\'t edit by hand -->'
END = '<!-- POLICY END -->'

# The website blocks nothing itself, so refuse a policy that could run code
UNSAFE = re.compile(r'<\s*(script|iframe|frame|object|embed)\b|\son\w+\s*=|javascript:', re.I)


def main():
    policy_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_POLICY
    with open(policy_path, encoding='utf-8') as f:
        policy = f.read().strip()
    if UNSAFE.search(policy):
        sys.exit('Stopped: the policy contains a script, frame or on...= attribute. Use Termly\'s HTML export, not its script embed.')

    with open(PAGE, encoding='utf-8') as f:
        page = f.read()
    if page.count(START) != 1 or page.count(END) != 1:
        sys.exit('Stopped: privacy/index.html must contain the POLICY START and POLICY END lines once each.')

    before, rest = page.split(START)
    _, after = rest.split(END)
    with open(PAGE, 'w', encoding='utf-8') as f:
        f.write(before + START + '\n' + policy + '\n' + END + after)
    print('Updated privacy/index.html from ' + os.path.normpath(policy_path))


if __name__ == '__main__':
    main()
