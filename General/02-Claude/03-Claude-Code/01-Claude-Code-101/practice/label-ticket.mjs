export function labelTicket(text) {
  if (text === '') return 'needs_clarification';

  const normalized = text.toLowerCase();
  if (normalized.includes('hoàn phí')) return 'billing';
  if (normalized.includes('lỗi')) return 'technical';

  return 'general';
}
