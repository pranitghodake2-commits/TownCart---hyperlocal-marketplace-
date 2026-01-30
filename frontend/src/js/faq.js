/**
 * TownCart FAQ Module
 * FAQ data and smart keyword-based search.
 */

/**
 * FAQ entries: question, answer, and optional keywords for matching.
 * Keywords improve search when user phrases don't match the question exactly.
 */
export const FAQ_DATA = [
  // Bargaining process
  {
    id: 'bargain-1',
    question: 'How does bargaining work on TownCart?',
    answer: 'When you view a product, you can enter a price you\'re willing to pay. The shopkeeper sets a minimum and maximum acceptable range. If your offer falls within that range, it\'s accepted. You get a limited number of attempts per product (set by the shop). If all attempts are used, you can still buy at a fixed discount price.',
    keywords: ['bargain', 'negotiate', 'offer', 'price', 'how', 'work', 'bargaining', 'deal', 'discount', 'attempts'],
  },
  {
    id: 'bargain-2',
    question: 'How many times can I bargain for a product?',
    answer: 'Each product has a maximum number of bargaining attempts set by the shopkeeper (usually 1–5). You\'ll see how many attempts you have left on the product page. Once you use them all, you can either accept the automatic discount or buy at the original price.',
    keywords: ['attempts', 'times', 'bargain', 'limit', 'maximum', 'how many', 'bargaining'],
  },
  {
    id: 'bargain-3',
    question: 'What if my bargain offer is rejected?',
    answer: 'If your offer is below the shop\'s minimum acceptable price, it will be rejected. You can try again with a higher offer until you run out of attempts. After that, you can still purchase at a discount (if the shop offers one) or at the original price.',
    keywords: ['rejected', 'offer', 'failed', 'minimum', 'try again', 'bargain'],
  },
  // Price locking
  {
    id: 'lock-1',
    question: 'What is price locking?',
    answer: 'When you agree on a price (either by bargaining, accepting the original price, or using the discount), you can "lock" that price for a limited time (e.g. 30 minutes). While locked, no one else can buy the product at that price, and you can complete your order without the price changing.',
    keywords: ['lock', 'price lock', 'lock price', 'reserve', 'hold', 'time', 'how long', 'what is'],
  },
  {
    id: 'lock-2',
    question: 'How long does a price lock last?',
    answer: 'A price lock typically lasts for 30 minutes. You\'ll see the expiry time on the product and in "My Price Locks." Complete your order before the lock expires, or the product becomes available for others again.',
    keywords: ['lock', 'duration', 'expire', 'expiry', 'minutes', 'how long', 'time limit'],
  },
  {
    id: 'lock-3',
    question: 'Can I release a price lock?',
    answer: 'Yes. From "My Price Locks" you can release a lock if you change your mind. The product will then be available for other customers. You won\'t be charged for releasing a lock.',
    keywords: ['release', 'unlock', 'cancel lock', 'remove', 'change mind', 'price lock'],
  },
  // Order cancellation
  {
    id: 'cancel-1',
    question: 'How do I cancel an order?',
    answer: 'As a customer, you can request cancellation by contacting the shop or support. Shopkeepers can cancel an order from their Orders page (e.g. pending orders). Once an order is confirmed or in progress, cancellation may depend on shop policy—contact the shop for details.',
    keywords: ['cancel', 'cancellation', 'cancel order', 'stop', 'undo', 'how to cancel'],
  },
  {
    id: 'cancel-2',
    question: 'Will I get a refund if I cancel my order?',
    answer: 'Refund policy depends on the shop and the order status. For cancelled orders before confirmation, many shops offer full refunds. Contact the shop or TownCart support for your specific case.',
    keywords: ['refund', 'cancel', 'money back', 'payment', 'cancellation'],
  },
  // Damaged product return
  {
    id: 'return-1',
    question: 'What if I receive a damaged or wrong product?',
    answer: 'If you receive a damaged, defective, or wrong item, contact the shop first through TownCart. You can also reach out to TownCart support at support@towncart.com. Keep photos of the product and packaging. Return or replacement is handled according to the shop\'s policy and local regulations.',
    keywords: ['damaged', 'return', 'defective', 'wrong product', 'broken', 'refund', 'exchange', 'complaint'],
  },
  {
    id: 'return-2',
    question: 'How do I return a product?',
    answer: 'Start by contacting the shop via your order details or TownCart support. They will guide you on whether to return the item in person (e.g. at pickup) or by delivery. Return policies and time limits may vary by shop.',
    keywords: ['return', 'send back', 'exchange', 'how to return', 'damaged', 'refund'],
  },
  // Delivery vs pickup
  {
    id: 'delivery-1',
    question: 'What is the difference between delivery and pickup?',
    answer: 'Delivery means the shop (or partner) brings the order to your address. Pickup means you go to the shop to collect your order. You choose one of these options when completing your order after locking a price.',
    keywords: ['delivery', 'pickup', 'difference', 'collect', 'bring', 'address', 'vs', 'option'],
  },
  {
    id: 'delivery-2',
    question: 'How do I choose delivery or pickup?',
    answer: 'When you complete your order from "My Price Locks," you\'ll see options for Pickup or Delivery. Select the one you prefer before confirming. Delivery may have additional charges or minimum order—check with the shop.',
    keywords: ['choose', 'delivery', 'pickup', 'option', 'select', 'how', 'order'],
  },
  {
    id: 'delivery-3',
    question: 'Is there a delivery fee?',
    answer: 'Delivery fees and minimum order values depend on the shop. Check the product or shop page, or contact the shop before ordering. Some shops offer free delivery above a certain order amount.',
    keywords: ['delivery', 'fee', 'cost', 'charge', 'free delivery', 'minimum order'],
  },
  // Following shops & notifications
  {
    id: 'follow-1',
    question: 'How do I follow a shop?',
    answer: 'On a shop\'s page, click the "Follow" button. Once you follow, you\'ll get notifications when that shop adds new products or sends updates. You can unfollow anytime from the same page.',
    keywords: ['follow', 'following', 'shop', 'subscribe', 'how to follow', 'notifications'],
  },
  {
    id: 'follow-2',
    question: 'What notifications will I receive?',
    answer: 'You can receive notifications when shops you follow add new products or send announcements. You\'ll also get updates related to your orders (e.g. status changes). Manage notifications from the Notifications page.',
    keywords: ['notifications', 'alerts', 'follow', 'new products', 'updates', 'announcements', 'orders'],
  },
  {
    id: 'follow-3',
    question: 'How do I turn off notifications?',
    answer: 'You can unfollow a shop to stop receiving its updates. Notifications are shown in the Notifications page in the nav. Full control over notification preferences may be available in your account or via support.',
    keywords: ['notifications', 'off', 'disable', 'unfollow', 'mute', 'stop', 'turn off'],
  },
];

const NO_MATCH_MESSAGE = 'Sorry, we couldn\'t find an answer. Please contact support.';

/**
 * Split input into keywords (words, case-insensitive).
 * Removes empty strings and very short tokens.
 */
function getKeywords(input) {
  if (!input || typeof input !== 'string') return [];
  return input
    .trim()
    .toLowerCase()
    .split(/\s+/)
    .map((s) => s.replace(/[^\w'-]/g, ''))
    .filter((s) => s.length > 1);
}

/**
 * Get searchable text for an FAQ (question + keywords), lowercased.
 */
function getSearchableText(faq) {
  const parts = [faq.question.toLowerCase(), ...(faq.keywords || [])];
  return parts.join(' ');
}

/**
 * Count how many user keywords appear in the FAQ's question and keywords.
 * Case-insensitive.
 */
function countMatches(faq, userKeywords) {
  const searchable = getSearchableText(faq);
  let count = 0;
  for (const kw of userKeywords) {
    if (searchable.includes(kw)) count += 1;
  }
  return count;
}

/**
 * Search FAQs by natural-language-style input.
 * - Case-insensitive
 * - Splits input into keywords
 * - Matches against question and keywords
 * - Ranks by number of matched keywords
 * - Returns sorted array of matching FAQs; empty array if none
 */
export function searchFAQ(userInput) {
  const keywords = getKeywords(userInput);
  if (keywords.length === 0) {
    return { results: [], noMatchMessage: null };
  }

  const scored = FAQ_DATA.map((faq) => ({
    faq,
    score: countMatches(faq, keywords),
  }));

  const results = scored
    .filter(({ score }) => score > 0)
    .sort((a, b) => b.score - a.score)
    .map(({ faq }) => faq);

  return {
    results,
    noMatchMessage: results.length === 0 ? NO_MATCH_MESSAGE : null,
  };
}

/**
 * Return all FAQs (e.g. for initial display or "show all").
 */
export function getAllFAQ() {
  return FAQ_DATA;
}
