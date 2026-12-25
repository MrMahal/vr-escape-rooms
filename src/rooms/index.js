export const ROOMS = [
  { id: 'mansion', title: "Clockmaker's Mansion", sub: 'Three rooms, about an hour. Every clock has stopped.', load: () => import('./mansion.js') },
  { id: 'temple', title: 'The Lost Temple', sub: 'A jungle ruin, ten puzzles, and a sun that needs waking.', load: () => import('./temple.js') },
  { id: 'wizard', title: "The Wizard's Academy", sub: 'Potions, portraits, and a dragon egg due at dawn.', load: () => import('./wizard.js') },
  { id: 'palace', title: "The Maharaja's Palace", sub: 'Mirrors, jewels, and a city waiting for fireworks.', load: () => import('./palace.js') },
  { id: 'space', title: 'Halcyon Station', sub: 'A sleeping space station, a chatty robot, and a long way home.', load: () => import('./space.js') },
  // { id: 'museum', title: 'Museum Heist', sub: 'Midnight, a fake jewel, and a stone cat with a plan.', load: () => import('./museum.js') },
];
