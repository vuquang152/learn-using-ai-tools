import assert from 'node:assert/strict';
import { test } from 'node:test';
import { labelTicket } from './label-ticket.mjs';

test('an empty ticket needs clarification', () => {
  assert.equal(labelTicket(''), 'needs_clarification');
});

test('a refund request is a billing ticket', () => {
  assert.equal(labelTicket('Muốn hoàn phí'), 'billing');
});

test('an upload error is a technical ticket', () => {
  assert.equal(labelTicket('Lỗi khi tải PDF'), 'technical');
});
