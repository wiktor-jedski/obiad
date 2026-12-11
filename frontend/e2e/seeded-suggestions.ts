const FOOD_NAMES = {
  1: { en: "Pizza Margherita", pl: "Pizza margherita" },
  2: { en: "Pizza Capricciosa", pl: "Pizza capricciosa" },
  3: { en: "Lasagna", pl: "Lazania" },
  4: { en: "Pierogi", pl: "Pierogi" },
  5: { en: "Chicken breast", pl: "Pierś z kurczaka" },
  6: { en: "Pork chop", pl: "Kotlet wieprzowy" },
  7: { en: "Beef steak", pl: "Stek wołowy" },
  8: { en: "Mixed berries", pl: "Owoce jagodowe" },
  9: { en: "Apple juice", pl: "Sok jabłkowy" },
  10: { en: "Milk", pl: "Mleko" },
  11: { en: "Skyr yogurt", pl: "Jogurt skyr" },
  12: { en: "Greek yogurt", pl: "Jogurt grecki" },
  13: { en: "Gyoza", pl: "Pierożki gyoza" },
  14: { en: "Oat milk", pl: "Napój owsiany" },
  15: { en: "Kebab", pl: "Kebab" },
  16: { en: "Gyros", pl: "Gyros" },
  17: { en: "Polish chicken soup", pl: "Rosół" },
  18: { en: "Butter", pl: "Masło" },
  19: { en: "Olive oil", pl: "Oliwa z oliwek" },
  20: { en: "Protein shake", pl: "Shake białkowy" },
  21: { en: "Beef cheeseburger", pl: "Cheeseburger wołowy" },
  22: { en: "Fried chicken wings", pl: "Smażone skrzydełka z kurczaka" },
  23: { en: "Turkey breast", pl: "Pierś z indyka" },
  24: { en: "Pickled cucumbers", pl: "Ogórki kiszone" },
  25: { en: "Tomatoes", pl: "Pomidory" },
  26: { en: "Pancakes", pl: "Naleśniki" },
  27: { en: "Omelette", pl: "Omlet" },
  28: { en: "Oatmeal", pl: "Owsianka" },
  29: { en: "Paella", pl: "Paella" },
  30: { en: "Pho", pl: "Zupa pho" },
  31: { en: "Beetroot borscht", pl: "Barszcz czerwony" },
  32: { en: "Coleslaw", pl: "Surówka coleslaw" },
  33: { en: "Mondongo", pl: "Zupa mondongo" },
  34: { en: "Bandeja paisa", pl: "Bandeja paisa" },
  35: { en: "Pastel de nata", pl: "Pastel de nata" },
  36: { en: "Cheesecake", pl: "Sernik" },
  37: { en: "Orange juice", pl: "Sok pomarańczowy" },
  38: { en: "Goulash", pl: "Gulasz" },
} as const;

type FoodID = keyof typeof FOOD_NAMES;

function ranked(language: "en" | "pl", ids: readonly FoodID[]) {
  return ids.map((foodObjectId) => ({
    foodObjectId,
    name: FOOD_NAMES[foodObjectId][language],
  }));
}

/** Expected suggestion order and labels for queries against the dummy catalog. */
export const SEEDED_SUGGESTIONS = {
  en: {
    chicken: ranked(
      "en",
      [
        5, 22, 17, 10, 26, 18, 36, 30, 32, 38, 13, 16, 15, 3, 28, 29, 4, 25, 33,
        14, 19, 27, 6, 7, 9, 12, 37, 20, 11, 8, 35, 23, 34, 21, 24, 2, 1, 31,
      ],
    ),
    chick: ranked(
      "en",
      [
        5, 22, 17, 10, 30, 13, 16, 15, 18, 36, 14, 29, 26, 32, 38, 3, 28, 4, 33,
        19, 27, 6, 25, 9, 7, 37, 12, 20, 11, 34, 8, 23, 35, 2, 1, 21, 31, 24,
      ],
    ),
    pizza: ranked(
      "en",
      [
        1, 2, 13, 10, 29, 30, 16, 15, 4, 18, 38, 3, 28, 26, 32, 33, 14, 19, 27,
        6, 25, 7, 36, 9, 20, 34, 11, 5, 12, 8, 37, 35, 23, 24, 31, 21, 17, 22,
      ],
    ),
    margherita: ranked(
      "en",
      [
        1, 29, 18, 13, 16, 3, 10, 14, 28, 27, 4, 9, 36, 32, 38, 15, 8, 33, 19,
        37, 26, 30, 6, 25, 34, 7, 35, 11, 20, 23, 5, 12, 2, 21, 31, 22, 24, 17,
      ],
    ),
    "chicken breast": ranked(
      "en",
      [
        5, 23, 7, 36, 15, 8, 32, 22, 12, 19, 26, 4, 20, 11, 9, 34, 31, 18, 38,
        16, 3, 10, 28, 27, 37, 29, 35, 24, 6, 25, 13, 33, 14, 30, 1, 17, 21, 2,
      ],
    ),
    zzzzzz: ranked(
      "en",
      [
        13, 18, 16, 15, 10, 29, 30, 38, 3, 28, 4, 32, 33, 14, 27, 26, 25, 19, 6,
        7, 36, 9, 11, 12, 37, 34, 8, 20, 23, 5, 35, 1, 2, 31, 21, 24, 22, 17,
      ],
    ),
  },
  pl: {
    kurczak: ranked(
      "pl",
      [
        5, 22, 15, 36, 38, 16, 29, 17, 3, 18, 10, 27, 28, 4, 30, 11, 26, 25, 12,
        9, 7, 23, 20, 34, 14, 24, 19, 8, 13, 37, 32, 33, 31, 35, 6, 2, 1, 21,
      ],
    ),
    mleko: ranked(
      "pl",
      [
        10, 18, 27, 38, 16, 15, 29, 4, 17, 26, 36, 3, 28, 25, 30, 7, 11, 9, 12,
        13, 20, 33, 34, 14, 24, 19, 8, 35, 23, 6, 31, 5, 1, 37, 32, 2, 21, 22,
      ],
    ),
    chick: ranked(
      "pl",
      [
        16, 15, 18, 10, 27, 17, 36, 38, 28, 29, 3, 4, 25, 26, 30, 11, 12, 20, 9,
        7, 34, 14, 24, 19, 23, 8, 13, 33, 31, 35, 5, 2, 1, 6, 37, 32, 21, 22,
      ],
    ),
    zzzzzz: ranked(
      "pl",
      [
        38, 16, 15, 3, 18, 10, 27, 29, 17, 36, 4, 30, 28, 25, 26, 11, 7, 9, 33,
        34, 31, 12, 14, 24, 19, 13, 23, 8, 35, 5, 1, 20, 6, 2, 37, 32, 21, 22,
      ],
    ),
  },
} as const;
