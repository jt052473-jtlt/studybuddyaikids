import { buddyBoost } from '../core/buddyBoost.js';

export function showBuddyBoostBubble(customText = null) {
  const holder = document.getElementById('app') || document.body;
  const bubble = document.createElement('div');
  bubble.className = 'buddy-boost-bubble';
  const text = customText || buddyBoost.randomLine();
  bubble.innerHTML = `
    <span style="font-size: 20px;">🧸</span>
    <span>"${text}"</span>
  `;
  bubble.style.position = 'fixed';
  bubble.style.bottom = '100px';
  bubble.style.left = '50%';
  bubble.style.transform = 'translateX(-50%) translateY(20px)';
  bubble.style.backgroundColor = '#6C63FF';
  bubble.style.color = '#FFFFFF';
  bubble.style.padding = '12px 24px';
  bubble.style.borderRadius = '30px';
  bubble.style.boxShadow = '0 10px 25px rgba(108, 99, 255, 0.4)';
  bubble.style.fontSize = '18px';
  bubble.style.fontWeight = '700';
  bubble.style.zIndex = '9999';
  bubble.style.opacity = '0';
  bubble.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
  bubble.style.display = 'flex';
  bubble.style.alignItems = 'center';
  bubble.style.gap = '8px';
  bubble.style.pointerEvents = 'none';

  holder.appendChild(bubble);

  requestAnimationFrame(() => {
    bubble.style.opacity = '1';
    bubble.style.transform = 'translateX(-50%) translateY(0)';
  });

  setTimeout(() => {
    bubble.style.opacity = '0';
    bubble.style.transform = 'translateX(-50%) translateY(-20px)';
    setTimeout(() => bubble.remove(), 350);
  }, 3000);
}
