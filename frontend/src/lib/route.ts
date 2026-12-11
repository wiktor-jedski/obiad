/** Browser routes served by the single-page client. */
export type AppRoute =
  | { readonly name: "search" }
  | { readonly name: "sources" }
  | { readonly name: "meal"; readonly mealId: number }
  | { readonly name: "substitutions"; readonly mealId: number };

const MEAL_PATH = /^\/meals\/([^/]+)\/?$/;

const SUBSTITUTIONS_PATH = /^\/meals\/([^/]+)\/substitutions\/?$/;

/** Parses one document URL path into the rendered route. */
export function parseRoute(pathname: string): AppRoute {
  const substitutions = SUBSTITUTIONS_PATH.exec(pathname);
  if (substitutions) {
    const id = substitutions[1];
    return {
      name: "substitutions",
      mealId: /^[1-9]\d*$/.test(id) ? Number(id) : 0,
    };
  }
  const meal = MEAL_PATH.exec(pathname);
  if (meal) {
    const id = meal[1];
    return {
      name: "meal",
      mealId: /^[1-9]\d*$/.test(id) ? Number(id) : 0,
    };
  }
  if (pathname === "/sources") {
    return { name: "sources" };
  }
  return { name: "search" };
}

/** Returns the meal page URL for a Food Object ID. */
export function mealPath(mealId: number): string {
  return `/meals/${mealId}`;
}

/** Returns the substitution view URL for a Food Object ID. */
export function substitutionsPath(mealId: number): string {
  return `/meals/${mealId}/substitutions`;
}
