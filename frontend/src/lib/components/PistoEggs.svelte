<svelte:options namespace="svg" />

<script lang="ts">
  import PistoPan from "./PistoPan.svelte";

  let { step, progress }: { step: number; progress: number } = $props();

  // The last egg is the portion lifted by the serving spoon.
  const eggs = [
    { x: 104, y: 114, angle: -8 },
    { x: 166, y: 124, angle: 5 },
    { x: 146, y: 104, angle: -4 },
    { x: 202, y: 111, angle: 6 },
  ];
  const portion = eggs[eggs.length - 1];
  const parsley = [
    { x: 91, y: 113, angle: -14 },
    { x: 111, y: 119, angle: 29 },
    { x: 124, y: 106, angle: -47 },
    { x: 134, y: 123, angle: 43 },
    { x: 146, y: 112, angle: -13 },
    { x: 156, y: 101, angle: 16 },
    { x: 175, y: 125, angle: -34 },
    { x: 183, y: 102, angle: 58 },
    { x: 192, y: 113, angle: 24, onPortion: true },
    { x: 200, y: 122, angle: -45 },
    { x: 211, y: 109, angle: 9, onPortion: true },
  ];
  const bubbles = [
    [87, 120],
    [128, 112],
    [160, 112],
    [184, 117],
    [221, 115],
  ];
  const ink = "#342d27";
  const shell = "#e2ad7d";
  const leftShell = "M1 -12 C-10 -13 -21 -8 -21 0 C-21 6 -12 12 -1 12";
  const rightCurve = "C11 13 20 7 20 0 C20 -7 13 -11 1 -12";
  const crack = "L2 5 -3 2 2 -4 -2 -6 1 -12";

  function phase(p: number, start: number, end: number) {
    const t = Math.max(0, Math.min(1, (p - start) / (end - start)));
    return t * t * (3 - 2 * t);
  }

  function bowlX(p: number) {
    return 71 + 145 * phase(p, 0.11, 0.78) + 25 * phase(p, 0.82, 1);
  }
  function bowlY(p: number) {
    return 58 - 95 * phase(p, 0.82, 1);
  }

  const lid = $derived(
    step === 14
      ? 1 - phase(progress, 0, 0.16)
      : step === 15
        ? phase(progress, 0.06, 0.85)
        : step === 16
          ? 1 - phase(progress, 0.76, 0.98)
          : 0,
  );
  const set = $derived(
    step < 16 ? 0 : step === 16 ? phase(progress, 0.05, 0.73) : 1,
  );
  const lift = $derived(step === 18 ? phase(progress, 0.49, 0.91) : 0);
  const liftX = $derived(17 * lift);
  const liftY = $derived(-45 * lift);
</script>

{#snippet egg(x: number, y: number, angle: number, spread: number)}
  <g transform="translate({x} {y}) rotate({angle * spread})">
    <g transform="scale({0.4 + 0.6 * spread} {1.4 - 0.4 * spread})">
      <path
        d="M-20 0 C-19 -5 -15 -7 -10 -6 C-6 -6 -4 -10 2 -9 C8 -9 8 -6 14 -6 C22 -6 24 1 17 4 C13 6 11 4 8 7 C3 11 -2 7 -7 8 C-15 10 -22 6 -20 0Z"
        fill="#fff6de"
        fill-opacity={0.31 + 0.69 * set}
        stroke="#f4e2bf"
        stroke-opacity={0.52 + 0.48 * set}
        stroke-width="1.3"
      />
      <path
        d="M-15 0 Q-13 -3 -10 -3"
        fill="none"
        stroke="#fff8df"
        stroke-width="1.6"
      />
    </g>
    <ellipse
      cx="-1"
      cy="-1"
      rx={7 + spread}
      ry="6.2"
      fill="#f8ab28"
      stroke="#ac6428"
      stroke-width="1.5"
    />
    <path
      d="M-5 -3 Q-4 -5 -1 -5"
      fill="none"
      stroke="#ffe49a"
      stroke-width="2.1"
    />
  </g>
{/snippet}

{#snippet shells(x: number, t: number, first: boolean)}
  {@const approach = phase(t, 0, 0.23)}
  {@const raise = phase(t, 0.28, 0.46)}
  {@const open = phase(t, 0.46, 0.68)}
  {@const leave = phase(t, 0.7, 0.99)}
  <!-- Strike the back rim with the bottom of the intact egg. -->
  {@const contactY = 115 - 25 * Math.sqrt(1 - ((x - 153) / 88) ** 2) - 12}
  {@const startY = first ? 43 : -19}
  {@const y =
    startY +
    (contactY - startY) * approach +
    (60 - contactY) * raise -
    91 * leave}
  <g
    transform="translate({x - (first ? 55 : 0) * (1 - approach)} {y})"
    stroke-width="1.9"
  >
    {#if t < 0.46}
      <path d="{leftShell} {rightCurve}Z" fill={shell} />
      <path
        d="M-14 -4 Q-11 -8 -6 -8"
        fill="none"
        stroke="#ffdfb4"
        stroke-width="2.3"
      />
      {#if t >= 0.23}
        <path
          d="M-1 12 {crack}"
          pathLength="1"
          stroke-dasharray="{phase(t, 0.23, 0.33)} 1.1"
          fill="none"
        />
      {/if}
    {:else}
      <g transform="translate({-13 * open - 10 * leave} 0) rotate({28 * open})">
        <path d="{leftShell} {crack}Z" fill={shell} />
        <path
          d="M-14 -4 Q-11 -8 -6 -8"
          fill="none"
          stroke="#ffdfb4"
          stroke-width="2.3"
        />
      </g>
      <path
        transform="translate({13 * open + 10 * leave} 0) rotate({-28 * open})"
        d="M-1 12 {rightCurve} L-2 -6 2 -4 -3 2 2 5Z"
        fill={shell}
      />
    {/if}
  </g>
{/snippet}

{#snippet spoon()}
  {@const approach = phase(progress, 0.03, 0.33)}
  {@const scoop = phase(progress, 0.32, 0.49)}
  <g
    transform="translate({portion.x +
      43 -
      22 * approach -
      21 * scoop +
      liftX} {portion.y - 41 + 38 * approach + 3 * scoop + liftY})"
  >
    <path
      d="M11 -2 L46 -47 Q49 -52 53 -48 Q56 -45 52 -41 L18 0Z"
      fill="#bd8959"
      stroke-width="2.2"
    />
    <path d="M-25 -1 Q-24 11 -2 13 Q16 14 25 1 L24 -3Z" fill="#8c9e97" />
    <ellipse cy="-1" rx="25" ry="9" fill="#d1d8c6" />
    <g opacity={scoop}>
      <path
        d="M-22 -1 Q-19 -9 -10 -7 Q-1 -12 8 -7 Q19 -8 22 -1 Q26 6 9 8 Q-5 13 -21 6Z"
        fill="#b75138"
        stroke="#87412f"
        stroke-width="1.1"
      />
      <path d="M-18 3 l5 1 -1 4 -6 -1Z" fill="#8a985b" stroke-width="1" />
      <path d="M9 5 l5 -2 2 4 -5 2Z" fill="#de9459" stroke-width="1" />
    </g>
  </g>
{/snippet}

<PistoPan stage={8} heat={step <= 16 ? "medium" : "off"} {lid}>
  <g
    stroke={ink}
    stroke-width="1.8"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    {#if step === 16}
      {#each bubbles as [x, y], i (x)}
        {@const pulse = (progress * 2.4 + i * 0.37) % 1}
        <ellipse
          cx={x}
          cy={y - pulse}
          rx={1 + 2.3 * pulse}
          ry={0.7 + 1.6 * pulse}
          opacity={Math.sin(Math.PI * pulse)}
          fill="#de8460"
          stroke="#904333"
          stroke-width="1"
        />
      {/each}
    {:else if step === 18}
      {@render spoon()}
    {/if}

    {#each eggs as e, i (e.x)}
      {#if step === 14}
        {@const t = (progress - 0.1 - i * 0.185) / 0.34}
        {#if t >= 0.46}
          {@const drop = phase(t, 0.5, 0.83)}
          {@render egg(
            e.x,
            60 + (e.y - 60) * drop,
            e.angle,
            phase(t, 0.74, 0.94),
          )}
        {/if}
        {#if (t >= 0 || i === 0) && t < 1}
          {@render shells(e.x, t, i === 0)}
        {/if}
      {:else}
        {@render egg(
          e.x + (e === portion ? liftX : 0),
          e.y + (e === portion ? liftY : 0),
          e.angle,
          1,
        )}
      {/if}
    {/each}

    {#if step >= 17}
      {#each parsley as leaf, i (leaf.x)}
        {@const release = 0.19 + i * 0.055}
        {#if step === 18 || progress >= release}
          {@const fall =
            step === 18 ? 1 : phase(progress, release, release + 0.17)}
          {@const x =
            leaf.x +
            (bowlX(release) - leaf.x) * (1 - fall) +
            (leaf.onPortion ? liftX : 0)}
          {@const y =
            bowlY(release) +
            (leaf.y - bowlY(release)) * fall ** 2 +
            (leaf.onPortion ? liftY : 0)}
          <g
            transform="translate({x} {y}) rotate({leaf.angle +
              82 * (1 - fall)})"
            stroke="#40532f"
            stroke-width="1"
          >
            <path
              d="M-1 2 Q-6 1 -5 -3 L-2 -2 Q-3 -5 0 -6 Q2 -5 2 -2 L5 -3 Q6 1 1 2 L0 4Z"
              fill="#83a754"
            />
          </g>
        {/if}
      {/each}
      {#if step === 17}
        {@const tilt =
          phase(progress, 0.07, 0.24) - phase(progress, 0.78, 0.93)}
        <g
          transform="translate({bowlX(progress)} {bowlY(progress)}) rotate({42 *
            tilt})"
        >
          <path d="M-39 -1 Q-36 13 -23 15 Q-6 15 0 0Z" fill="#dfb88e" />
          <ellipse cx="-19.5" cy="-1" rx="19.5" ry="4.7" fill="#9e7859" />
          <g
            transform="translate(0 -1) scale({1 -
              phase(progress, 0.18, 0.75)} 1)"
          >
            <path
              d="M-35 0 Q-32 -5 -26 -3 L-23 -7 -17 -4 Q-12 -8 -8 -4 L-3 -2 -1 0 Q-12 4 -31 2Z"
              fill="#83a754"
              stroke="#526c3c"
              stroke-width="1.2"
            />
          </g>
        </g>
      {/if}
    {/if}
  </g>
</PistoPan>
