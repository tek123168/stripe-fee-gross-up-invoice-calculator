#!/usr/bin/env node
export function grossUpUsCard(targetNet, pct = 0.029, fixed = 0.30) {
  const gross = Math.round(((targetNet + fixed) / (1 - pct)) * 100) / 100;
  return { gross, fee: Math.round((gross - targetNet) * 100) / 100 };
}

export function grossUpUsAch(targetNet, pct = 0.008, cap = 5.0) {
  const uncapped = targetNet / (1 - pct);
  if (uncapped * pct >= cap) return { gross: Math.round((targetNet + cap) * 100) / 100, fee: cap };
  const gross = Math.round(uncapped * 100) / 100;
  return { gross, fee: Math.round((gross - targetNet) * 100) / 100 };
}

const net = Number(process.argv[2] || 1500);
const card = grossUpUsCard(net);
const ach = grossUpUsAch(net);
console.log(`Target Net: $${net.toFixed(2)} | Card: $${card.gross.toFixed(2)} (fee $${card.fee.toFixed(2)}) | ACH: $${ach.gross.toFixed(2)} (fee $${ach.fee.toFixed(2)})`);
