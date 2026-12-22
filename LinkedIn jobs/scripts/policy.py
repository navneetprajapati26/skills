"""Offline reference functions. No account access or persistent data."""
import html
import re
from datetime import timedelta

FIELDS = set("""sender_name sender_first_name sender_email name first_name company
designation position role employer experience yoe skills achievement relevant_achievement
current_ctc expected_ctc location relocate notice_period product_name product_url
portfolio linkedin github phone resume_url job_url company_line personalized_line signature""".split())
TOKEN = re.compile(r'{(\w+)}')
BLOCK = re.compile(r'{{#if (\w+)}}(.*?){{/if}}', re.S)
STOP = {'do not contact', 'unsubscribed', 'rejected', 'bounced', 'delivery failed'}


def render(text, values, *, salary=False, subject=False, rich=False, attached=False):
    data = {k: str(v).strip() for k, v in values.items() if v is not None}
    for key in ('name', 'first_name'):
        data[key] = data.get(key) or 'Hiring Team'
    if not salary:
        for key in ('current_ctc', 'expected_ctc'):
            data.pop(key, None)
    if subject and any(c in text for c in '\r\n'):
        raise ValueError('multiline subject')
    plain = BLOCK.sub(lambda m: m[2], text)
    keys = set(TOKEN.findall(plain)) | {m[1] for m in BLOCK.finditer(text)}
    if keys - FIELDS or re.search('[{}]', TOKEN.sub('', plain)):
        raise ValueError('invalid template')
    text = BLOCK.sub(lambda m: m[2] if data.get(m[1]) else '', text)
    note = 'My resume and LinkedIn are included below.'
    text = text.replace(note, 'I have attached my resume.' if attached else
                        'My resume is linked below.' if data.get('resume_url')
                        and data['resume_url'] in data.get('signature', '') else '')
    sep = ' | ' if subject else '\n'
    lines = []
    for line in text.split(sep):
        missing = {k for k in TOKEN.findall(line) if not data.get(k)}
        if missing & {'position', 'company', 'sender_name', 'sender_first_name',
                      'role', 'employer', 'experience'}:
            raise ValueError('missing required facts')
        if not missing:
            lines.append(TOKEN.sub(lambda m: data[m[1]], line).strip())
    out = re.sub(r'\n{3,}', '\n\n', sep.join(lines)).strip()
    out = re.sub(r'(?m)^Quick details\n(?!- )', '', out)
    if not out or re.search('[{}]', out) or subject and re.search(r'[\r\n]', out):
        raise ValueError('unsafe output')
    return html.escape(out).replace('\n', '<br>') if rich else out


def due(start, days=5, holidays=()):
    while days > 0:
        start += timedelta(days=1)
        if start.weekday() < 5 and start not in holidays:
            days -= 1
    return start


def unique(rows, *keys):
    seen = set()
    for row in rows:
        ids = {(k, str(row[k]).strip().casefold()) for k in keys if row.get(k)}
        duplicate = bool(ids & seen)
        seen.update(ids)
        if ids and not duplicate:
            yield row


def decision(row, *, today, follow=False, maximum=1):
    """Evaluate a normalized, reconciled snapshot after identity and scope checks."""
    if not re.fullmatch(r'[^@\s,;<>]+@[^@\s,;<>]+\.[^@\s,;<>]+', row.get('address', '')):
        return 'invalid'
    if STOP.intersection(str(v).strip().lower() for v in row.values()):
        return 'blocked'
    if row.get('reply') not in ('None', 'Automatic acknowledgement'):
        return 'hold'
    if row.get('requires_pdf') and not row.get('uploaded'):
        return 'attachment'
    if not follow:
        return {'Sent': 'skip', 'Ready': 'send', 'Not Sent': 'send',
                'Drafted': 'reuse'}.get(row.get('initial'), 'reconcile')
    if row.get('initial') != 'Sent' or not row.get('thread_verified'):
        return 'review'
    count = row.get('count')
    if not isinstance(count, int) or count < 0 or not row.get('due'):
        return 'review'
    if row.get('follow') == 'Sent' and not count:
        return 'review'
    if row.get('follow') not in ('Pending', 'Sent') or count >= maximum or today < row['due']:
        return 'hold'
    return 'reply'


def dispatch(port, key, *, preview=False, follow=False, maximum=1):
    """Adapter contract for one authorized action. Exceptions stop the batch."""
    with port.exclusive(key, readonly=preview):
        row = port.read(key)
        proof = port.history(key, follow)
        if proof:
            if not preview:
                port.record(key, proof)
            return 'matched'
        action = decision(row, today=port.today, follow=follow, maximum=maximum)
        if preview or action not in ('send', 'reuse', 'reply'):
            return action
        attempt = port.reserve(key, follow)
        if not attempt or port.owner(key) != attempt:
            raise RuntimeError('reservation conflict')
        try:
            proof = port.deliver_and_verify(key, action)
            if not proof:
                raise RuntimeError('unknown delivery')
        except Exception:
            port.unknown(key)
            raise
        port.record(key, proof)
        if not port.confirmed(key, proof):
            raise RuntimeError('tracking interrupted')
        return 'confirmed'


def preflight(*, tracker, gmail, providers, preview=False):
    if preview:
        return 'read only'
    if not tracker:
        return 'setup'
    return ('gmail' if gmail else 'pause mail', next(iter(providers), 'skip lookup'))


def columns(headers, required, aliases):
    index = {}
    for i, name in enumerate(headers):
        key = name.strip().casefold()
        if not key:
            continue
        key = aliases.get(key, key)
        if key in index:
            raise ValueError('ambiguous headers')
        index[key] = i
    return {name: index.get(name.casefold()) for name in required}


def revision(history, text=None, *, restore=None, temporary=False):
    """One template's ordered versions. Caller persists permanent changes only."""
    if restore is not None:
        if not 1 <= restore <= len(history):
            raise ValueError('unknown version')
        text = history[restore - 1]
    if text is None:
        return history, history[-1]
    return (history if temporary else [*history, text]), text


def allowed_changes(command):
    if 'preview' in command.casefold().split():
        return set()
    return {'write'}  # Further permissions depend on the selected mode.


def pending_action(first_degree, prior_message, eligible):
    if not first_degree:
        return 'pending'
    return 'record only' if prior_message or not eligible else 'referral'
