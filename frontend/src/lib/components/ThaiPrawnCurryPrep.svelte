<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { gingerOutline, root } from './NuttyChickenCurryFood.svelte';

  let { progress: p }: { progress: number } = $props();
  const id = $props.id();
  const rows = [-22, -13, -6, 1, 8, 17];
  const columns = [-32, -24, -17, -10, -3, 4, 11, 18, 24, 32];
  const strips = rows.slice(0, -1), blocks = columns.slice(0, -1);
  const score = $derived(4 * part(p, .48, .64));
  const chop = $derived(8 * part(p, .65, .92));
  const wide = $derived(ease(p, .935, 1));
  const zoom = $derived(mix(1, .66, wide));
  const camera = $derived(160 + 320 * ease(p, .365, .48) - 166 * wide);
  // Cut the long strips nearest the cook first, making room in front of each cut.
  function gap(row: number) {
    let distance = 0;
    for (let r = 1; r <= row; r++) distance += 2 * ease(score, 4 - r + .71, 4 - r + .94);
    return distance;
  }
</script>

<g transform="translate(160 {120 + 9 * wide}) scale({zoom}) translate({-camera} -120)">
  <OnionPrep action="dice" progress={part(p, 0, .36)} />
  <g transform="translate(320 0)">
    {@render board()}
    <g transform="translate(160 121) scale(1.38)">
      <defs>
        <g id="{id}-root">{@render root()}</g>
        <clipPath id="{id}-outline"><path d={gingerOutline} /></clipPath>
      </defs>
      {#each strips as y, r (y)}
        {@const firstLooseStrip = 5 - Math.min(4, Math.floor(score + .29))}
        {#if r === 0 || r >= firstLooseStrip}
          {@const bottom = r === 0 ? rows[firstLooseStrip] : rows[r + 1]}
          {@const gy = gap(r)}
          {@const contact = .08 + .60 * (bottom + gy + 27) / 57}
          {@const cuts = Math.min(8, Math.floor(chop + 1 - contact))}
          {#if cuts < 8}
            <clipPath id="{id}-uncut-{r}"><rect x={columns[cuts]} {y} width={32 - columns[cuts]} height={bottom - y} /></clipPath>
            <g transform="translate(0 {gy})"><use href="#{id}-root" clip-path="url(#{id}-uncut-{r})" /></g>
          {/if}
          {#each blocks as x, c (x)}
            {#if c < cuts || cuts === 8}
              {@const release = ease(chop, Math.min(c, 7) + contact, Math.min(c, 7) + contact + .13)}
              {@const w = columns[c + 1] - x}
              {@const h = bottom - y}
              {@const dx = (c === 8 ? 4 : -8 - (c * 5 + r * 3) % 12) * release}
              {@const dy = (4 + (c * 17 + r * 11) % 19) * release}
              {@const angle = ((41 * c + 53 * r) % 95 - 47) * release}
              <clipPath id="{id}-chip-{r}-{c}"><rect {x} {y} width={w} height={h} /></clipPath>
              <g transform="translate({dx} {gy + dy}) rotate({angle} {x + w / 2} {y + h / 2})">
                <g clip-path="url(#{id}-chip-{r}-{c})">
                  <use href="#{id}-root" />
                  <g clip-path="url(#{id}-outline)" opacity={release}>
                    <rect {x} {y} width={w} height={h} rx="1" fill={(c + r) % 3 ? '#f2d594' : '#dfb776'} stroke="#a27949" stroke-width="1" />
                  </g>
                </g>
              </g>
            {/if}
          {/each}
        {/if}
      {/each}
      {#if p >= .47 && p < .65}
        {@const cut = Math.min(3, Math.floor(score))}
        {@const f = score - cut}
        {@const back = ease(f, .73, 1)}
        {@const x = -34 + 70 * (ease(f, .06, .71) - back)}
        {@const y = mix(rows[4 - cut], rows[Math.max(1, 3 - cut)], back)}
        <g opacity={ease(p, .47, .485) - ease(p, .637, .65)}><ChefKnife transform="translate({x} {y - 10 * Math.sin(back * Math.PI)}) rotate(-157) scale(.43) translate(48 22)" /></g>
      {:else if p >= .65 && p < .94}
        {@const cut = Math.min(7, Math.floor(chop))}
        {@const f = chop - cut}
        {@const down = part(f, .08, .68) - ease(f, .69, .88)}
        {@const x = mix(columns[cut + 1], columns[Math.min(8, cut + 2)], ease(f, .88, 1))}
        <g opacity={ease(p, .65, .657) - ease(p, .92, .94)}><ChefKnife transform="translate({x} {-27 + 57 * down}) rotate(-103) scale(.52) translate(48 22)" /></g>
      {/if}
    </g>
  </g>
</g>
