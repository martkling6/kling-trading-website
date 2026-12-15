/** Kling Trading: client-safe offer validity and price selection. */
export function isOfferActive(offer, now = new Date()) {
  if (!offer || !offer.expires_at || !offer.requires_code) return false;
  const expiry = Date.parse(offer.expires_at);
  return Number.isFinite(expiry) && now.getTime() < expiry;
}
export function matchingOffers(model, offers, now = new Date()) {
  return offers.filter(o => isOfferActive(o, now) && o.families.includes(model.family) && o.options.includes(model.option));
}
export function bestVerifiedOffer(model, offers, now = new Date()) {
  return matchingOffers(model, offers, now)
    .filter(o => o.checkout_verified === true && typeof o.percent === 'number')
    .sort((a,b) => b.percent-a.percent)[0] ?? null;
}
export function priceDisplay(model, offers, now = new Date()) {
  const offer = bestVerifiedOffer(model, offers, now);
  return {regular: model.base_price_usd, discounted: offer ? Math.round(model.base_price_usd * (1-offer.percent/100)*100)/100 : null, code: offer?.code ?? null, status: model.verification_status};
}
