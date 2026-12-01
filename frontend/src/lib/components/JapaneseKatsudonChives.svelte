<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  let { progress }: { progress: number } = $props();
  const id = $props.id();
  const stalks = [-15, -8, -1, 6, 13];
  const edges = Array.from({length: 15}, (_, i) => -56 + 8*i);
  const segments = edges.slice(0,-1);
  const cuts = segments.length - 1;
  const t = $derived(cuts * part(progress,.04,.90));
  const cut = $derived(Math.min(cuts-1, Math.floor(t)));
  const phase = $derived(t-cut);
  const bladeX = $derived(mix(edges[cut+1],edges[Math.min(cuts,cut+2)],ease(phase,.78,1)));
  const stroke = $derived(part(phase,.06,.65)-ease(phase,.68,.87));
</script>

{@render board()}
<defs>
  {#each stalks as y,r (y)}
    <g id="{id}-stem{r}">
      <path d="M{-55+r%3} {y} Q-25 {y-2} 7 {y-.8} Q35 {y+1} {55-r%2} {y-2} L{55-r%2} {y+1} Q26 {y+4} 6 {y+2.7} Q-27 {y+2} {-55+r%3} {y+4}Z" fill={r%2?'#4d864a':'#659652'} stroke="#376344" stroke-width="1" />
      <path d="M{-50+r} {y+1} Q-25 {y-.4} 5 {y+.5} T49 {y-.1}" fill="none" stroke="#a4be73" stroke-width=".9" />
    </g>
  {/each}
  {#each segments as left,c (left)}<clipPath id="{id}-seg{c}"><rect x={left} y="-22" width="8" height="46" /></clipPath>{/each}
</defs>
<g transform="translate(169 122)">
  {#each stalks as y,r (y)}
    {#each segments as left,c (left)}
      {@const hit = .06 + .59*(34+y+2)/69}
      {@const opened = Math.max(0, Math.min(cuts-c, Math.floor(t-hit)-c+1))}
      {@const release = ease(t, Math.min(c,cuts-1)+hit, Math.min(c,cuts-1)+hit+.14)}
      <!-- Detached pieces slide left as new cuts open; the uncut length never moves. -->
      {@const gap = c===cuts ? 2*release : -2.35*(Math.max(0,opened-1)+(opened ? ease(t, c+opened-1+hit,c+opened-1+hit+.14) : 0))}
      <g transform="translate({gap} {release*((r-2)*1.45+(c%2)*1.3)})">
        <use href="#{id}-stem{r}" clip-path="url(#{id}-seg{c})" />
        {#if c<cuts && release>0}<ellipse cx={left+7.45} cy={y+1.25} rx=".85" ry="1.6" fill="#b1cd78" stroke="#447847" stroke-width=".65" opacity={release} />{/if}
      </g>
    {/each}
  {/each}
</g>
<g opacity={1-ease(progress,.91,.985)}><ChefKnife transform="translate({169+bladeX} {122-34+69*stroke}) rotate(-106) scale(.66) translate(48 22)" /></g>
