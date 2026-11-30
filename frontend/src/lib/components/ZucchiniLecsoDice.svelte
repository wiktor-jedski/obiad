<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import GridDice from './ZucchiniLecsoGridDice.svelte';
  import { board, part, mix, ease, zucchini } from './ZucchiniKitchen.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { bite } from './LazankiWithSauerkrautAndSausageFood.svelte';
  let { progress:p }: { progress:number } = $props();
  const id=$props.id();
  const stations=[[-11,-18],[146,-18],[-11,63],[146,63]];
  const xs=[-40,-24,-8,8,24,40];
  const rightEdges=xs.slice(1);
</script>

{#snippet link()}
  <path d="M-36 -10 Q-22 -8 -9 -6 Q14 -4 33 -10 Q41 -11 41 -1 Q43 8 36 11 Q16 18 -10 15 Q-26 14 -36 11 Q-43 7 -41 0 Q-41 -8 -36 -10Z" fill="#ab5943" stroke="#794636" />
  <path d="M-30 -6 Q-9 0 7 -1 M16 -1 l14 -4 M1 11 q13 .6 24 -4" fill="none" stroke="#d78a64" stroke-width="2" />
  <ellipse cx="-36" cy="1" rx="4.8" ry="10" fill="#d89271" stroke="#935640" stroke-width="1.3" />
  <path d="m-36 -4 1 1 m-3 3 1 -1 m1 5 1 .5" stroke="#f7cb9e" stroke-width="1.8" />
{/snippet}

{#snippet dice(zuke:boolean,t:number,active:boolean)}
  {@const slit=ease(t,.06,.27)}
  {@const open=ease(t,.27,.39)}
  {@const clock=part(t,.39,.945)*4}
  {@const k=Math.min(3,Math.floor(clock))}
  {@const f=clock-k}
  {@const separated=Math.min(4,Math.floor(clock+.42))}
  <g transform="translate(155 122) scale(1.69)">
    <defs><g id="{id}-{zuke}-food">
      {#if zuke}<clipPath id="{id}-trimmed"><rect x="-38" y="-18" width="76" height="36" /></clipPath><g clip-path="url(#{id}-trimmed)" transform="translate(0 0)"><g transform="translate(-47 0)">{@render zucchini()}</g></g><ellipse cx="-38" rx="2" ry="6.4" fill="#d6e5ad" stroke="#658c57" />
      {:else}{@render link()}{/if}
    </g></defs>
    {#if t<=.27}
      <use href="#{id}-{zuke}-food" />
    {:else}
      {#each [0,1] as r (r)}
        <g transform="translate(0 {(r?4.7:-4.7)*open})">
          {#each rightEdges as right,c (right)}
            {#if c<separated || separated===4}
              {@const away=ease(clock,Math.min(c,3)+.58,Math.min(c,3)+.93)}
              <g transform="translate({(xs[c]+right)/2+(c-2)*4.3*away} {(r?6:-4)+(r?1:-1)*1.5*away}) scale(.85 .68)">{#if zuke}{@render chunk('zucchini')}{:else}{@render bite('sausage',c,0)}{/if}</g>
            {/if}
          {/each}
          {#if separated<4}
            {@const left=separated?xs[separated]:-44}
            <clipPath id="{id}-{zuke}-{r}"><rect x={left} y={r?1:-19} width={45-left} height={r?19:20} /></clipPath>
            <g clip-path="url(#{id}-{zuke}-{r})"><use href="#{id}-{zuke}-food" /><path d="M-38 1 H39" stroke={zuke?'#dce8a9':'#e7aa85'} stroke-width="2" opacity={open} /></g>
          {/if}
        </g>
      {/each}
    {/if}
    {#if active && t<.39}<ChefKnife transform="translate({mix(17,-4,slit)} {-17+27*(ease(t,0,.07)-open)}) rotate(-15) scale(.83)" />
    {:else if active && t<.985}<g opacity={1-ease(t,.945,.985)}><ChefKnife transform="translate({mix(xs[k+1],xs[Math.min(4,k+2)],ease(f,.8,1))} {-8+26*(ease(f,.025,.58)-ease(f,.6,.81))}) rotate(-104) scale(.36) translate(48 22)" /></g>{/if}
  </g>
{/snippet}

{#each stations as xy,i (xy)}
  {@const t=part(p*4-i)}
  {@const active=p*4>=i && p*4<i+1}
  <g transform="translate({xy[0]} {xy[1]}) scale(.566 .70)">
    {#if i===2}
      {#if t===0 && !active}{@render board()}{@render peeledOnion()}{:else}<OnionPrep action="dice" progress={t} />{/if}
    {:else}
      {@render board()}
      {#if i===1}<g transform="translate(154 120) scale(1.21 .97)"><GridDice kind="pepper" progress={t} knife={active} /></g>
      {:else}{@render dice(i===0,t,active)}{/if}
    {/if}
  </g>
{/each}
