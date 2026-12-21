"""Relay Zero · offline eligibility and deadline digest for Muse."""
import argparse
import csv
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit

WAT = timezone(timedelta(hours=1), 'WAT')
ORDER = ('delivery', 'followup', 'pitch', 'fixed', 'bounty')
CHECKS = ('trusted', 'nigeria', 'kyc', 'payout', 'android')
FIELDS = ('id title kind status trusted nigeria kyc payout android '
          'min_followers cost_ngn minutes deadline_wat reward action url').split()
DATE = '%Y-%m-%d %H:%M'

def stamp(value):
    return datetime.strptime(value, DATE).replace(tzinfo=WAT)

def number(value):
    if not value.isascii() or not value.isdecimal():
        raise ValueError('Expected a non-negative integer')
    return int(value)

def check(row, cfg, now):
    if row['status'] != 'ready':
        return 'inactive'
    if row['kind'] not in ORDER or not row['id'] or len(row['id']) > 12:
        return 'invalid'
    for field in CHECKS:
        if row[field] != 'yes':
            return field
    if number(row['min_followers']) > cfg['followers']:
        return 'followers'
    if number(row['cost_ngn']) != 0:
        return 'cost'
    minutes = number(row['minutes'])
    if not 1 <= minutes <= 1440:
        return 'duration'
    for field, limit in [('title', 60), ('action', 120), ('reward', 50)]:
        if not row[field] or len(row[field]) > limit:
            return 'text'
    url = row['url']
    if url:
        link = urlsplit(url)
        if (link.scheme != 'https' or not link.hostname or link.username is not None
                or len(url) > 180 or ' ' in url or '\\' in url):
            return 'url'
    due = row['deadline_wat']
    deadline = stamp(due) if due != 'none' else datetime.max.replace(tzinfo=WAT)
    if deadline < now + timedelta(minutes=minutes + cfg['buffer_minutes']):
        return 'too late'
    return ORDER.index(row['kind']), deadline, minutes, row['id']

def digest(source, cfg, now, audit=False):
    for key in ('followers', 'budget_minutes', 'buffer_minutes'):
        if type(cfg.get(key)) is not int or not 0 <= cfg[key] <= 1000000:
            raise ValueError('Invalid config: ' + key)
    if cfg['budget_minutes'] > 1440 or cfg['buffer_minutes'] > 1440:
        raise ValueError('Minute settings must fit one day')
    reader = csv.DictReader(source)
    if reader.fieldnames != FIELDS:
        raise ValueError('Use the exact header from sample.csv')
    options, seen, used, blocks = [], set(), 0, []
    skipped = 0
    def skip(line, reason):
        nonlocal skipped
        if reason != 'inactive':
            skipped += 1
        if audit:
            print(f'Line {line}: {reason}', file=sys.stderr)
    for raw in reader:
        line = reader.line_num
        if None in raw or None in raw.values():
            skip(line, 'column count')
            continue
        row = {k: ' '.join(v.split()) for k, v in raw.items()}
        if row['id'] and row['id'] in seen:
            raise ValueError(f'Duplicate ID at line {line}; reconcile before sending')
        seen.add(row['id'])
        try:
            result = check(row, cfg, now)
        except (ValueError, OverflowError):
            result = 'invalid or unknown'
        if isinstance(result, str):
            skip(line, result)
        else:
            options.append((result, row, line))
    bounty = False
    for (_, deadline, minutes, _), row, line in sorted(options):
        if len(blocks) == 3 or (bounty and row['kind'] == 'bounty'):
            skip(line, 'daily limit')
            continue
        finish = used + minutes
        if (finish > cfg['budget_minutes'] or
                now + timedelta(minutes=finish + cfg['buffer_minutes']) > deadline):
            skip(line, 'schedule')
            continue
        used = finish
        bounty |= row['kind'] == 'bounty'
        due = deadline.strftime('%d %b %H:%M WAT') if row['deadline_wat'] != 'none' else 'No deadline'
        blocks.append(f"{len(blocks)+1}. [{row['id']}] {row['title']} · {minutes}m\n"
                      f"{row['action']}\n{row['reward']} · {due}"
                      + ('\n' + row['url'] if row['url'] else ''))
    heading = now.strftime('RELAY · %d %b %H:%M WAT') + f' · {used}m'
    footer = f'{skipped} ready rows skipped.'
    if blocks:
        footer += ' Reply DONE <id> or BLOCKED <id>.'
    else:
        blocks = ['No verified fit. Draft one pitch offline; do not spend.']
    return '\n\n'.join([heading, *blocks, footer])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', type=Path)
    parser.add_argument('--config', type=Path, default=Path(__file__).with_name('config.json'))
    parser.add_argument('--now', help='Replay at YYYY-MM-DD HH:MM in WAT')
    parser.add_argument('--audit', action='store_true', help='Reasons to stderr only')
    args = parser.parse_args()
    try:
        cfg = json.loads(args.config.read_text(encoding='utf-8'))
        now = stamp(args.now) if args.now else datetime.now(WAT)
        with args.csv_file.open(encoding='utf-8-sig', newline='') as source:
            print(digest(source, cfg, now, args.audit))
    except (OSError, ValueError, csv.Error, AttributeError, OverflowError) as error:
        parser.error(str(error))

if __name__ == '__main__':
    main()
