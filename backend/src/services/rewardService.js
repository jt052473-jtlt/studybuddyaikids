import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REWARDS_PATH = path.join(__dirname, '../../data/rewards.json');

export class RewardService {
  constructor() {
    this.rewards = JSON.parse(fs.readFileSync(REWARDS_PATH, 'utf8'));
  }

  rollMysteryBox() {
    const roll = Math.random();
    let accumulated = 0;
    let selectedTier = this.rewards.mysteryBoxes.tiers[0];

    for (const tier of this.rewards.mysteryBoxes.tiers) {
      accumulated += tier.dropRate;
      if (roll <= accumulated) {
        selectedTier = tier;
        break;
      }
    }

    const availableStickers = this.rewards.stickers;
    const unlockedSticker = availableStickers[Math.floor(Math.random() * availableStickers.length)];

    return {
      tier: selectedTier.name,
      starBonus: selectedTier.starBonus,
      sticker: unlockedSticker
    };
  }

  getPraiseDialogue(gradeBand = 'k-2') {
    const pool = this.rewards.dialogues[gradeBand] || this.rewards.dialogues['k-2'];
    return pool[Math.floor(Math.random() * pool.length)];
  }
}

export const rewardService = new RewardService();
