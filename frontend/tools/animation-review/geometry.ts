/** One measured drawing or warning, with its playback time in milliseconds. */
export interface Observation {
  time: number;
  detail: string;
  severity: number;
}

/** A shared drawing in one caller layout, not a verdict on the whole step. */
export interface GeometryGroup {
  name: string;
  sample: Observation;
  warnings: Observation[];
}

/** Isolated browser-side measurement state for a single step. */
export interface GeometryProbe {
  sample(svg: SVGSVGElement, time: number): void;
  result(): GeometryGroup[];
}

/** Build a probe in the Playwright document. Only the summary crosses the browser boundary. */
export function createGeometryProbe(): GeometryProbe {
  const groups = new Map<
    string,
    {
      sample: Observation;
      warnings: Map<string, Observation>;
      settled: boolean;
      minRatio: number;
      maxRatio: number;
    }
  >();
  const visibility = { opacityProperty: true, visibilityProperty: true };
  const fixed = (value: number) => value.toFixed(2);
  const px = (value: number) => `${value.toFixed(1)}px`;
  const blade = [
    [-39, -21],
    [-22, -18],
    [0, -20],
    [5, -6],
    [21, -13],
  ];
  const grip = [
    [37, -20],
    [55, -22],
    [72, -23],
    [81, -24],
  ];

  function span(node: SVGGraphicsElement) {
    const m = node.getScreenCTM();
    return m ? node.getBBox().width * Math.hypot(m.a, m.b) : 0;
  }

  function visibleAt(
    node: SVGGraphicsElement,
    m: DOMMatrix,
    x: number,
    y: number,
  ) {
    return node.contains(
      document.elementFromPoint(
        m.a * x + m.c * y + m.e,
        m.b * x + m.d * y + m.f,
      ),
    );
  }

  // Ignore the rear of the ellipse: a pile can rise above the far rim. Test
  // visible food, not the bounding rectangle of a piece behind the near wall.
  function outsideBowl(
    piece: SVGGraphicsElement,
    m: DOMMatrix,
    toRim: DOMMatrix,
    bowl: SVGEllipseElement,
  ) {
    const toBowl = toRim.multiply(m);
    const { x, y, width, height } = piece.getBBox();
    const rx = bowl.rx.baseVal.value,
      ry = bowl.ry.baseVal.value;
    const cx = bowl.cx.baseVal.value,
      cy = bowl.cy.baseVal.value;
    for (let i = 0; i < 5; i++) {
      for (let j = 0; j < 5; j++) {
        const u = x + (width * (i + 0.5)) / 5;
        const v = y + (height * (j + 0.5)) / 5;
        const dx = (toBowl.a * u + toBowl.c * v + toBowl.e - cx) / rx;
        const dy =
          Math.max(0, toBowl.b * u + toBowl.d * v + toBowl.f - cy) / ry;
        if (dx * dx + dy * dy > 1 && visibleAt(piece, m, u, v)) return true;
      }
    }
    return false;
  }

  function clearance(node: SVGGraphicsElement, opening: SVGGraphicsElement) {
    const dish = node.getBoundingClientRect();
    const rack = opening.getBoundingClientRect();
    return Math.min(
      dish.left - rack.left,
      rack.right - dish.right,
      dish.top - rack.top,
      rack.bottom - dish.bottom,
    );
  }

  function layoutOf(node: SVGGraphicsElement) {
    return (
      node.closest("[data-layout]")?.getAttribute("data-layout") ??
      "unmarked layout"
    );
  }

  function bowlReferences(marked: SVGGraphicsElement[]) {
    const bowls = new Map<
      string,
      { bowl: SVGEllipseElement; toRim: DOMMatrix } | null
    >();
    for (const bowl of marked) {
      if (
        bowl.dataset.geometry !== "bowl" ||
        !(bowl instanceof SVGEllipseElement)
      )
        continue;
      const layout = layoutOf(bowl);
      const m = bowl.getScreenCTM();
      // Do not guess which bowl receives a piece in an ambiguous layout.
      bowls.set(
        layout,
        m && !bowls.has(layout) ? { bowl, toRim: m.inverse() } : null,
      );
    }
    return bowls;
  }

  function sample(svg: SVGSVGElement, time: number) {
    const marked = Array.from(
      svg.querySelectorAll<SVGGraphicsElement>("[data-geometry]"),
    ).filter(
      (node) =>
        !node.closest("defs, clipPath, symbol, mask, pattern, marker") &&
        node.checkVisibility(visibility),
    );
    const boards = marked.filter((n) => n.dataset.geometry === "board");
    const bowls = bowlReferences(marked);
    const opening = marked.find((n) => n.dataset.geometry === "oven-opening");
    const foods = marked.filter((n) => n.dataset.geometry === "food");
    const board = boards.length === 1 ? span(boards[0]) : 0;
    const food = foods.length === 1 ? span(foods[0]) : 0;
    for (const node of marked) {
      const role = node.dataset.geometry;
      if (role !== "knife" && role !== "piece" && role !== "covered-dish")
        continue;
      const phase = node.closest("[data-phase]")?.getAttribute("data-phase");
      if (phase === "turn") continue;
      const m = node.getScreenCTM();
      if (!m) continue;
      inspect(node, role, phase, m);
    }

    function inspect(
      node: SVGGraphicsElement,
      role: string,
      phase: string | null | undefined,
      m: DOMMatrix,
    ) {
      const layout = layoutOf(node);
      const name = `${role}/${layout}`;
      const sx = Math.hypot(m.a, m.b),
        sy = Math.hypot(m.c, m.d);
      const cosine = sx && sy ? Math.abs(m.a * m.c + m.b * m.d) / (sx * sy) : 1;
      const stretch = Math.abs(sx - sy) / Math.max(sx, sy, Number.EPSILON);
      let detail = `axes ${fixed(sx)}:${fixed(sy)}, |cos| ${fixed(cosine)}`;
      if (node.dataset.food) detail += ` ${node.dataset.food}`;
      if (phase) detail += ` ${phase}`;
      const group = groups.get(name) ?? {
        sample: { time, detail, severity: 0 },
        warnings: new Map<string, Observation>(),
        settled: false,
        minRatio: Infinity,
        maxRatio: 0,
      };
      function warn(reason: string, severity: number) {
        const old = group.warnings.get(reason);
        if (!old || old.severity < severity)
          group.warnings.set(reason, {
            time,
            detail: `${reason}: ${detail}`,
            severity,
          });
      }
      if (role === "knife") checkKnife(node, m);
      if (phase === "rest") checkFit(node, m);
      if (Math.max(stretch, cosine) > 0.03)
        warn("distorted", Math.max(stretch, cosine));
      if (!groups.has(name) || (phase === "rest" && !group.settled)) {
        group.settled = phase === "rest";
        group.sample = { time, detail, severity: 0 };
        groups.set(name, group);
      }

      function checkFit(node: SVGGraphicsElement, m: DOMMatrix) {
        if (role === "covered-dish" && opening) {
          const gap = clearance(node, opening);
          detail += `, oven clearance ${px(gap)}`;
          if (gap < -0.5) warn("outside oven", -gap);
        }
        const rim = bowls.get(layout);
        if (
          role === "piece" &&
          rim &&
          outsideBowl(node, m, rim.toRim, rim.bowl)
        ) {
          warn("visible past rim", 1);
        }
      }

      function checkKnife(node: SVGGraphicsElement, m: DOMMatrix) {
        const length = 133 * sx;
        // Perpendicular blade depth, not the length of a sheared vertical axis.
        const depth = sx ? (25 * Math.abs(m.a * m.d - m.b * m.c)) / sx : 0;
        const ratio = board ? length / board : 0;
        detail += `, length ${px(length)}, depth ${px(depth)}, board ${board ? fixed(ratio) : "unmeasured"}`;
        if (food) detail += `, food ${fixed(length / food)}`;
        if (board) {
          group.minRatio = Math.min(group.minRatio, ratio);
          group.maxRatio = Math.max(group.maxRatio, ratio);
          // Triage only. 280/2 and the SCALE-1 starting pose span roughly half to two thirds of the board.
          if (ratio < 0.32) warn("small on board", 1 - ratio);
          if (group.minRatio < 0.9 * group.maxRatio)
            warn("size changes on board", 1 - group.minRatio / group.maxRatio);
        }
        if (depth < 6) warn("thin at viewport", 1 - depth / 6);
        const exposed = (points: number[][]) =>
          points.filter(([x, y]) => visibleAt(node, m, x, y)).length;
        const visibleBlade = exposed(blade),
          visibleGrip = exposed(grip);
        if (visibleBlade < 3 || visibleGrip < 3) {
          detail += `, visible blade ${visibleBlade}/${blade.length}, grip ${visibleGrip}/${grip.length}`;
          warn(
            "clipped or obscured",
            1 - (visibleBlade + visibleGrip) / (blade.length + grip.length),
          );
        }
      }
    }
  }

  function result(): GeometryGroup[] {
    return Array.from(groups, ([name, { sample, warnings }]) => ({
      name,
      sample,
      warnings: [...warnings.values()],
    }));
  }
  return { sample, result };
}
