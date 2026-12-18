const tag = '<script type="module" src="/faq-chat.js"></script>';
const excluded = /\/(impressum|datenschutz|risikohinweis)\.html$/;

// The migrated pages are complete HTML documents rendered through an Astro Fragment.
export function addFaqChat(html: string, canonicalUrl: string): string {
  if (excluded.test(new URL(canonicalUrl).pathname) || html.includes(tag)) return html;
  return html.replace(/<\/body>/i, closingTag => tag + closingTag);
}
