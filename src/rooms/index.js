export const ROOMS = [
  { id: 'mansion', short: 'Every clock has stopped', title: "Clockmaker's Mansion", sub: 'Three rooms, about an hour. Every clock has stopped.', load: () => import('./mansion.js') },
  { id: 'temple', short: 'A sun that needs waking', title: 'The Lost Temple', sub: 'A jungle ruin, ten puzzles, and a sun that needs waking.', load: () => import('./temple.js') },
  { id: 'wizard', short: 'A dragon egg, due at dawn', title: "The Wizard's Academy", sub: 'Potions, portraits, and a dragon egg due at dawn.', load: () => import('./wizard.js') },
  { id: 'palace', short: 'Mirrors, jewels, fireworks', title: "The Maharaja's Palace", sub: 'Mirrors, jewels, and a city waiting for fireworks.', load: () => import('./palace.js') },
  { id: 'space', short: 'A long way from home', title: 'Halcyon Station', sub: 'A sleeping space station, a chatty robot, and a long way home.', load: () => import('./space.js') },
  { id: 'museum', short: 'A jewel, and a stone cat', title: 'Museum Heist', sub: 'Midnight, a fake jewel, and a stone cat with a plan.', load: () => import('./museum.js') },
  { id: 'galleon', short: 'A treasure, and an octopus', title: 'Pirate Galleon', sub: 'A quiet ship, an absent crew, and an octopus who knows things.', load: () => import('./galleon.js') },
  { id: 'train', short: 'Snow, steam and a dormouse', title: 'Midnight Express', sub: 'A night train asleep in the snow, and a dormouse who would like his breakfast.', load: () => import('./train.js') },
  { id: 'pharaoh', short: 'Puzzles, and a small blue hippo', title: "Pharaoh's Pyramid", sub: 'Bright paint, golden doors, and a pottery hippo who would like to see the sunrise.', load: () => import('./pharaoh.js') },
  { id: 'giant', short: 'You are the size of a thumb', title: "The Giant's Kitchen", sub: 'Biscuits as big as doors, and a ladybird who knows the way to the cake.', load: () => import('./giant.js') },
  { id: 'apartment', short: 'Champagne, and a sausage dog', title: 'Luxury Apartment', sub: 'New Year on the fortieth floor, and a sausage dog who has been told not to help.', load: () => import('./apartment.js') },
  { id: 'samurai', short: 'Tea at the top of the tower', title: 'The Samurai Castle', sub: 'Blossom, gold screens, and a paper crane who used to be a letter.', load: () => import('./samurai.js') },
];
