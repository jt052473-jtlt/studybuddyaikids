export const starSystem = {
  award(profile, { correct, streak }) {
    if (!correct) return profile.stars || 0;
    let gained = 10; // Base 10 stars
    if (streak === 3) gained += 5;
    if (streak === 5) gained += 10;
    if (streak === 10) gained += 25;
    return (profile.stars || 0) + gained;
  },
};
