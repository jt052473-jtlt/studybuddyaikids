const BOOST_LINES = [
  "You're doing awesome!",
  "Wow, look at you go!",
  "Buddy is so proud of you!",
  "Keep it up, superstar!",
  "You're on fire today!",
  "Smart thinking!",
  "Great focus! High five!",
  "Learning champion!"
];

export const buddyBoost = {
  randomLine() {
    return BOOST_LINES[Math.floor(Math.random() * BOOST_LINES.length)];
  },
};
