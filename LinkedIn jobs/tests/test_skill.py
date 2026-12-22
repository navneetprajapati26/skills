import json
import re
import unittest
from contextlib import nullcontext
from datetime import date
from pathlib import Path
from unittest.mock import Mock

from scripts.policy import decision, dispatch, due, render, unique

ROOT = Path(__file__).resolve().parents[1]
TODAY = date(2026, 1, 12)
BASE = dict(initial='Ready', address='candidate@example.invalid', reply='None')
FOLLOW = dict(BASE, initial='Sent', thread_verified=True, count=0, due=TODAY, follow='Pending')


def fake(**changes):
    port = Mock(today=TODAY)
    port.exclusive.return_value = nullcontext()
    port.read.return_value = BASE | changes
    port.history.return_value = None
    port.reserve.return_value = port.owner.return_value = 'attempt'
    port.deliver_and_verify.return_value = 'proof'
    return port


class Workflow(unittest.TestCase):
    def test_preview(self):
        for row in (BASE, FOLLOW, dict(BASE, initial='Drafted')):
            p = fake(**row)
            dispatch(p, 1, preview=True, follow=row == FOLLOW)
            self.assertEqual([c[0] for c in p.method_calls], ['exclusive', 'read', 'history'])

    def test_interruption(self):
        p = fake()
        p.record.side_effect = OSError
        with self.assertRaises(OSError):
            dispatch(p, 1)
        p.record.side_effect = None
        p.read.return_value['initial'] = 'Sending'
        p.history.return_value = 'proof'
        self.assertEqual(dispatch(p, 1), 'matched')
        p.deliver_and_verify.assert_called_once()

    def test_conflict(self):
        p = fake()
        p.owner.return_value = 'other'
        with self.assertRaises(RuntimeError):
            dispatch(p, 1)
        p.deliver_and_verify.assert_not_called()

    def test_failure(self):
        p = fake()
        p.deliver_and_verify.side_effect = TimeoutError
        with self.assertRaises(TimeoutError):
            dispatch(p, 1)
        p.unknown.assert_called_once()

    def test_sent_mismatch(self):
        p = fake()
        p.history.return_value = 'proof'
        dispatch(p, 1)
        p.record.assert_called_once_with(1, 'proof')
        p.deliver_and_verify.assert_not_called()

    def test_duplicate(self):
        for field in ('company', 'job'):
            rows = [BASE | {field: x} for x in ('A', 'B')]
            self.assertEqual(list(unique(rows, 'address')), rows[:1])

    def test_dates(self):
        self.assertEqual(due(date(2026, 1, 5)), TODAY)

    def test_render(self):
        data = dict(sender_name='Example', sender_first_name='E', role='Designer',
                    employer='Example', experience='two years', position='Designer',
                    company='A & B', current_ctc='private', signature='Regards')
        for path in (ROOT / 'templates').glob('*.md'):
            text = path.read_text()
            if path.stem in ('hr', 'leader', 'employee'):
                title, text = text.split('\n', 1)
                self.assertFalse(render(title, data, subject=True).endswith('|'))
            result = render(text, data, rich=True)
            for forbidden in ('private', '{', 'Portfolio', 'A & B'):
                self.assertNotIn(forbidden, result)
        with self.assertRaises(ValueError):
            render('{{#if phone}}{bad}{{/if}}', data)
        with self.assertRaises(ValueError):
            render('{company}', {'company': 'x\nBcc'}, subject=True)

    def test_files(self):
        for path in ROOT.rglob('*.json'):
            json.loads(path.read_text())
        for path in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if not link.startswith('https:'):
                    self.assertTrue((path.parent / link).exists(), link)
        self.assertTrue((ROOT / 'SKILL.md').read_text().startswith('---\nname: linkedin-jobs\n'))


def case(row, expected, follow):
    def check(self):
        self.assertEqual(decision(row, today=TODAY, follow=follow), expected)
    return check


for name, change, expected in [
    ('already_sent', dict(initial='Sent'), 'skip'),
    ('uncertain', dict(initial='Sending'), 'reconcile'),
    ('draft', dict(initial='Drafted'), 'reuse'),
    ('replied', dict(reply='Interested'), 'hold'),
    ('missing_resume', dict(requires_pdf=True), 'attachment'),
    ('failed_upload', dict(requires_pdf=True, uploaded=False), 'attachment'),
    ('invalid', dict(address='bad'), 'invalid'),
    ('away', dict(reply='Out of office'), 'hold'),
    ('rejected', dict(reply='Rejected'), 'blocked'),
    ('unsubscribe', dict(reply='Unsubscribed'), 'blocked'),
    ('bounce', dict(reply='Bounced'), 'blocked'),
]:
    setattr(Workflow, 'test_' + name, case(BASE | change, expected, False))
for name, change, expected in [
    ('sent_followup', dict(count=1, follow='Sent'), 'hold'),
    ('waiting', dict(due=due(TODAY)), 'hold'),
    ('due', {}, 'reply'),
    ('missing_thread', dict(thread_verified=False), 'review'),
]:
    setattr(Workflow, 'test_' + name, case(FOLLOW | change, expected, True))


class Setup(unittest.TestCase):
    def test_preflight(self):
        from scripts.policy import preflight
        for tracker, gmail, providers, expected in [
            (False, False, [], 'setup'),
            (True, True, ['Apollo'], ('gmail', 'Apollo')),
            (True, False, ['ContactOut'], ('pause mail', 'ContactOut')),
            (True, True, [], ('gmail', 'skip lookup')),
        ]:
            self.assertEqual(preflight(tracker=tracker, gmail=gmail, providers=providers), expected)

    def test_columns(self):
        from scripts.policy import columns
        self.assertEqual(columns(['Notes', 'Role', 'Company'], ['Company', 'Job Title', 'Job ID'],
                                 {'role': 'job title'}), {'Company': 2, 'Job Title': 1, 'Job ID': None})

    def test_versions(self):
        from scripts.policy import revision
        old = [(ROOT / 'templates/hr.md').read_text()]
        history, active = revision(old, 'Hello {first_name}')
        self.assertEqual(render(active, {}), 'Hello Hiring Team')
        self.assertEqual(revision(history, 'Once', temporary=True), (history, 'Once'))
        self.assertEqual(revision(history)[1], active)
        self.assertEqual(revision(history, restore=1)[0], history + old)

    def test_pending(self):
        from scripts.policy import pending_action
        self.assertEqual(pending_action(False, False, True), 'pending')
        self.assertEqual(pending_action(True, False, True), 'referral')
        self.assertEqual(pending_action(True, True, True), 'record only')

    def test_jobs(self):
        jobs = [{'id': x} for x in ('1', '2', '1')]
        self.assertEqual(list(unique(jobs, 'id')), jobs[:2])

    def test_limit(self):
        p = fake()
        p.deliver_and_verify.side_effect = PermissionError('quota')
        with self.assertRaises(PermissionError):
            for key in range(3):
                dispatch(p, key)
        p.deliver_and_verify.assert_called_once()

    def test_preview_modes(self):
        from scripts.policy import allowed_changes
        actions = Mock()
        for mode in ('email draft', 'email send', 'email followup', 'run', 'company', 'pending', 'setup'):
            if allowed_changes('/linkedin-jobs ' + mode + ' preview'):
                actions.write()
        self.assertFalse(actions.mock_calls)
