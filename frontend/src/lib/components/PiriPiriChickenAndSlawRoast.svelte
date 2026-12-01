<svelte:options namespace="svg" />
<script module lang="ts">
  import { definitions, bird, pan } from './ChickenWithHerbsFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { roastDefs, seasoned };
  const flecks=sites(35);
</script>
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { minutes } from './ChickenMandiFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { fork } from './CarbonaraFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bands=[-38,-21,-4,13,30,44];
</script>

{#snippet roastDefs(key:string)}
  {@render definitions(key)}
  <defs>
    <filter id="{key}-piri" color-interpolation-filters="sRGB">
      <feComponentTransfer><feFuncR type="linear" slope=".95" intercept=".014"/><feFuncG type="linear" slope=".60" intercept="-.012"/><feFuncB type="linear" slope=".45" intercept="-.018"/></feComponentTransfer>
    </filter>
  </defs>
{/snippet}
{#snippet seasoned(key:string,brown:number)}
  <g filter="url(#{key}-piri)">{@render bird(key,{brown})}</g>
  <g clip-path="url(#{key}-breast)" stroke="none">
    {#each flecks as f (f.i)}<path d="m-1.6 .8 1.1 -2 2.2 .3 -.8 1.6Z" transform="translate({-5+51*f.x} {39*f.y}) rotate({f.angle})" fill={f.i%4===0?'#f0bd73':f.i%4===1?'#704933':'#8c412e'}/>{/each}
  </g>
{/snippet}

{@render roastDefs(id)}
{#if step===3}
  {@const t=6*part(p,.19,.72)}
  {@const n=Math.min(5,Math.floor(t))}
  {@const sweep=ease(t-n,.055,.945)}
  {@const toFood=ease(p,.08,.19)}
  {@const withdraw=ease(p,.72,.81)}
  {@const x=168+1.31*mix(n%2?78:-66,n%2?-66:78,sweep)}
  {@const y=118+1.05*mix(bands[n],bands[Math.min(5,n+1)],ease(t-n,.945,1))}
  <path d="M66 110 Q70 87 90 83 H247 Q263 84 268 103 L281 143 Q286 166 266 172 H78 Q59 170 62 151Z" fill="#70969e" stroke="#506e75"/>
  <path d="M71 110 Q74 93 93 90 H244 Q258 90 262 106 L275 145 Q279 161 264 165 H82 Q66 164 68 152Z" fill="#c6dee0" stroke="#95b6bc"/>
  <mask id="{id}-spread" x="-86" y="-63" width="185" height="130" maskUnits="userSpaceOnUse">
    {#each bands as band,j (band)}
      {@const run=ease(t-j,.055,.945)}
      {#if run>0}<path d="M{j%2?78:-66} {band} H{mix(j%2?78:-66,j%2?-66:78,run)}" stroke="white" stroke-width="22" fill="none"/>{/if}
    {/each}
  </mask>
  <g transform="translate(168 118) scale(1.31 1.05)">
    {@render bird(id)}<g mask="url(#{id}-spread)">{@render seasoned(id,0)}</g>
  </g>
  {#if withdraw<1}<g opacity={1-withdraw} transform="translate(43 148) scale(.43 .52)">{@render bowl()}<ellipse rx="62" ry={12-4*part(t/6)} fill="#b95739" stroke="#974930"/>
    <path d="M-36 0 q10 -6 22 -2 m14 1 q12 -4 23 -1" fill="none" stroke="#e29361" stroke-width="3"/></g>{/if}
  {#if withdraw<1}<g transform="translate({mix(43,x,toFood)+23*withdraw} {mix(138+9*ease(p,0,.07),y,toFood)-28*Math.sin(Math.PI*toFood)-26*withdraw}) rotate({-14+20*sweep}) scale(.83)" opacity={1-withdraw}>
    {@render brushHead()}<path d="m-11 0 17 2 m-14 1 11 2" stroke="#ad5134" stroke-width="3.4"/>
  </g>{/if}
  {#if p>.77}<g opacity={ease(p,.77,.84)}>{@render minutes(48,43,'1 h',part(p,.82,.97),.76)}</g>{/if}
{:else if step===5}
  {@const place=ease(p,.03,.15)}
  {@const enter=ease(p,.18,.34)}
  {@const close=ease(p,.35,.42)}
  {@const reopen=ease(p,.68,.75)}
  {@const remove=ease(p,.76,.85)}
  {@const inside=enter-remove}
  {@const brown=ease(p,.42,.68)}
  {@const ovenVisible=ease(p,.15,.28)-ease(p,.79,.87)}
  {#snippet tray()}
    <g transform="translate({mix(158,160,inside)} {mix(115,106,inside)}) scale({mix(1,.70,inside)} {mix(1,.42,inside)}) translate(-158 -115)">
      {@render pan(.85*brown)}
      <g transform="translate(154 {114-45*(1-place)}) scale(1.04 .83)">{@render seasoned(id,brown)}</g>
      {#if p<.21}
        {@const liftOff=ease(p,.15,.21)}
        {#each [-1,1] as side (side)}
          <g transform="translate({154+side*(45+28*liftOff)} {111-45*(1-place)-23*liftOff}) scale({side*.9} .9) rotate(23)" opacity={1-liftOff}>{@render fork()}</g>
        {/each}
      {/if}
    </g>
  {/snippet}
  {#if ovenVisible>0}<g opacity={ovenVisible}><KitchenOven door={1-close+reopen} setting="190°C" timing="1 h 20 min" heat={1}>
    {#if inside===1}{@render tray()}{/if}
  </KitchenOven></g>{/if}
  {#if inside<1}{@render tray()}{/if}
  {#if p>.84}<g transform="translate(-29 -26)">{@render thermometer(.68+.32*ease(p,.84,.96),'74°C')}</g>{/if}
{:else if step===6}
  {@const tent=ease(p,.04,.48)}
  {@render pan(.85)}
  <g transform="translate(154 114) scale(1.04 .83)">{@render seasoned(id,1)}</g>
  <g transform="translate({147+9*tent} {mix(45,105,tent)}) rotate({-3*(1-tent)})" stroke-width="1.5">
    <!-- The far flap stops behind the legs; the open end is not sealed to the pan. -->
    <path d="M-59 -28 Q-44 -37 -26 -37 L44 -32 Q55 -32 62 -26 L89 -10 L67 -12 L46 -20Z" fill="#b7c5c6" stroke="#829398"/>
    <path d="M-59 -28 L-28 -37 Q-8 -38 15 -34 L47 -32 L73 29 Q65 32 51 24 Q38 19 21 24 Q2 32 -19 25 Q-35 22 -47 31 L-59 29 L-91 35 Q-83 11 -77 -1Z" fill="#dbe3e2" stroke="#8d9fa3"/>
    <path d="M-58 -26 L-37 -29 L-59 19 L-71 23Z M-34 -33 L-13 -23 L8 -26 L-3 -14Z M15 -30 L46 -30 L59 5 L42 -10Z" fill="#f3f5ef" stroke="none"/>
    <path d="M-83 25 L-62 12 L-38 -28 M-62 12 L-44 10 L-29 17 M-11 -24 L6 -12 L20 -16 L39 13 L55 21 M5 -10 L-7 -4 L-15 18" fill="none" stroke="#a9b9bd"/>
    <path d="M-87 30 L-61 25 L-49 27 M23 21 Q37 16 51 21 L66 26" fill="none" stroke="#b8c6c7"/>
  </g>
  {#if tent>.95}<g opacity={ease(p,.45,.56)}>{@render minutes(49,44,'20 min',part(p,.53,.97),.79)}</g>{/if}
{/if}
