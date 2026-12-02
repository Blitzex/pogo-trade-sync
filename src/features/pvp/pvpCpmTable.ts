/**
 * Official Pokémon GO CP Multipliers (CPM) from Level 1.0 to 51.0 (half-level steps)
 * and official Stardust / Candy / XL Candy power-up costs per half-level.
 */

// Index i corresponds to Level = 1 + i * 0.5 (length 101 -> Lv 1.0 .. Lv 51.0)
export const PVP_CPM_TABLE: readonly number[] = [
  0.094,        // 1.0
  0.1351374318, // 1.5
  0.16639787,   // 2.0
  0.192650919,  // 2.5
  0.21573247,   // 3.0
  0.2365726613, // 3.5
  0.25572005,   // 4.0
  0.2735303812, // 4.5
  0.29024988,   // 5.0
  0.3060573775, // 5.5
  0.3210876,    // 6.0
  0.3354450362, // 6.5
  0.34921268,   // 7.0
  0.3624577511, // 7.5
  0.37523559,   // 8.0
  0.387592416,  // 8.5
  0.39956728,   // 9.0
  0.4111935514, // 9.5
  0.4225,       // 10.0
  0.4329264191, // 10.5
  0.44310755,   // 11.0
  0.4530599578, // 11.5
  0.46279839,   // 12.0
  0.472336083,  // 12.5
  0.48168495,   // 13.0
  0.4908558003, // 13.5
  0.49985844,   // 14.0
  0.508701765,  // 14.5
  0.51739395,   // 15.0
  0.5259425113, // 15.5
  0.53435433,   // 16.0
  0.5426357675, // 16.5
  0.55079269,   // 17.0
  0.5588305762, // 17.5
  0.56675452,   // 18.0
  0.574569153,  // 18.5
  0.58227891,   // 19.0
  0.589887917,  // 19.5
  0.5974,       // 20.0
  0.6048236651, // 20.5
  0.61215729,   // 21.0
  0.6194041216, // 21.5
  0.62656713,   // 22.0
  0.6336491432, // 22.5
  0.64065295,   // 23.0
  0.6475809666, // 23.5
  0.65443563,   // 24.0
  0.6612192524, // 24.5
  0.667934,     // 25.0
  0.6745818959, // 25.5
  0.68116492,   // 26.0
  0.6876849038, // 26.5
  0.69414365,   // 27.0
  0.70054287,   // 27.5
  0.70688421,   // 28.0
  0.7131691091, // 28.5
  0.71939909,   // 29.0
  0.7255756136, // 29.5
  0.7317,       // 30.0
  0.7347410093, // 30.5
  0.73776948,   // 31.0
  0.7407855797, // 31.5
  0.74378943,   // 32.0
  0.7467812109, // 32.5
  0.74976104,   // 33.0
  0.7527290867, // 33.5
  0.75568551,   // 34.0
  0.7586303783, // 34.5
  0.76156384,   // 35.0
  0.7644860647, // 35.5
  0.76739717,   // 36.0
  0.7702972656, // 36.5
  0.7731865,    // 37.0
  0.7760649616, // 37.5
  0.77893275,   // 38.0
  0.7817900548, // 38.5
  0.78463697,   // 39.0
  0.7874735775, // 39.5
  0.7903,       // 40.0
  0.792803968,  // 40.5
  0.79530001,   // 41.0
  0.797800015,  // 41.5
  0.8003,       // 42.0
  0.802799995,  // 42.5
  0.8053,       // 43.0
  0.8078,       // 43.5
  0.81029999,   // 44.0
  0.812799985,  // 44.5
  0.81529999,   // 45.0
  0.81779999,   // 45.5
  0.82029999,   // 46.0
  0.82279999,   // 46.5
  0.82529999,   // 47.0
  0.82779999,   // 47.5
  0.83029999,   // 48.0
  0.83279999,   // 48.5
  0.83529999,   // 49.0
  0.83779999,   // 49.5
  0.84029999,   // 50.0
  0.84279999,   // 50.5
  0.84529999,   // 51.0 (Best Buddy Lv 50+1)
];

export function levelToIndex(level: number): number {
  return Math.max(0, Math.min(PVP_CPM_TABLE.length - 1, Math.round((level - 1) * 2)));
}

export function indexToLevel(index: number): number {
  return 1 + index * 0.5;
}

export function getCpmForLevel(level: number): number {
  return PVP_CPM_TABLE[levelToIndex(level)];
}

/**
 * Official Niantic Stardust, Candy, and XL Candy cost for a single half-level power-up
 * starting FROM `level` (e.g. level 20.0 -> 20.5).
 */
export function getStepPowerUpCost(level: number): {
  stardust: number;
  candy: number;
  xlCandy: number;
} {
  if (level >= 50) return { stardust: 0, candy: 0, xlCandy: 0 };

  const dustTiers: [number, number][] = [
    [3, 200],
    [5, 400],
    [7, 600],
    [9, 800],
    [11, 1000],
    [13, 1300],
    [15, 1600],
    [17, 1900],
    [19, 2200],
    [21, 2500],
    [23, 3000],
    [25, 3500],
    [27, 4000],
    [29, 4500],
    [31, 5000],
    [33, 6000],
    [35, 7000],
    [37, 8000],
    [39, 9000],
    [41, 10000],
    [43, 11000],
    [45, 12000],
    [47, 13000],
    [49, 14000],
    [50, 15000],
  ];

  let stardust = 15000;
  for (const [maxLv, cost] of dustTiers) {
    if (level < maxLv) {
      stardust = cost;
      break;
    }
  }

  let candy = 0;
  let xlCandy = 0;
  if (level < 40) {
    if (level < 11) candy = 1;
    else if (level < 21) candy = 2;
    else if (level < 26) candy = 3;
    else if (level < 31) candy = 4;
    else if (level < 33) candy = 6;
    else if (level < 35) candy = 8;
    else if (level < 37) candy = 10;
    else if (level < 39) candy = 12;
    else candy = 15;
  } else {
    if (level < 42) xlCandy = 10;
    else if (level < 44) xlCandy = 12;
    else if (level < 46) xlCandy = 15;
    else if (level < 48) xlCandy = 17;
    else xlCandy = 20;
  }

  return { stardust, candy, xlCandy };
}

export function calculatePowerUpCost(
  fromLevel: number,
  toLevel: number
): { stardust: number; candy: number; xlCandy: number } {
  const startIdx = levelToIndex(Math.min(50, Math.max(1, fromLevel)));
  const endIdx = levelToIndex(Math.min(50, Math.max(1, toLevel)));
  let stardust = 0;
  let candy = 0;
  let xlCandy = 0;
  for (let i = startIdx; i < endIdx; i++) {
    const step = getStepPowerUpCost(indexToLevel(i));
    stardust += step.stardust;
    candy += step.candy;
    xlCandy += step.xlCandy;
  }
  return { stardust, candy, xlCandy };
}
