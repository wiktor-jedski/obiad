<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { tin } from './RadishPieFood.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  export { stalk, fan, eggDish };
  export const arc = (t: number) => Math.sin(Math.PI * t);
  const flecks = sites(31);
  const foam = sites(20);
</script>

{#snippet stalk(raw = 0)}
  <path d="M-43 -8Q-55 -8 -57 -15Q-59 -20 -63 -20L-65 -16Q-60 -15 -59 -10Q-57 -5 -48 -3L-41 0 -43 -4 -35 -3 -41 -8 -36 -11Z" fill={raw ? '#66824f' : '#655e3b'} stroke="#4c4a31" stroke-width="1.4"/>
  <path d="M-59 -14q3 6 10 7" fill="none" stroke="#a39968" stroke-width="1.2"/>
{/snippet}

<!-- The shoulder stays attached to the calyx while the soft flesh spreads into a fan. -->
{#snippet fan(id: string, spread: number, coat = 0, cooked = 0, second = false)}
  {@const s = spread}
  {@const edge = `M-48 -7 Q-36 ${-14-s} -21 ${-13-6*s} C0 ${-13-10*s} 14 ${-23-8*s} ${34+5*s} ${-20-9*s} Q${52+5*s} ${-17-10*s} ${54+5*s} ${-5-13*s} Q${59+6*s} ${5-7*s} ${54+10*s} ${11-5*s} Q${50+14*s} ${18+8*s} ${37+8*s} ${19+10*s} C10 ${25+10*s} -15 ${5+12*s} -34 ${4+3*s} Q-46 5 -48 -7Z`}
  {#if s<1}<use href="#{id}-flesh"/>{/if}
  {#if s>0}
    <g opacity={Math.min(1,3*s)}>
      <path d={edge} fill={`url(#${id}-pulp)`} stroke="#9f8252" stroke-width="1.7"/>
      {#each [-2,-1,0,1,2] as rib (rib)}
        <path d="M{-39+2*Math.abs(rib)} {-5+rib*1.6} Q-15 {-4+rib*(3+3*s)} 0 {rib*(5+4*s)} T{47+3*(2-Math.abs(rib))} {rib*(6+5.4*s)}" fill="none" stroke={rib%2 ? '#f5e1ac' : '#b99a66'} stroke-width={rib%2 ? 2.8 : 1.8}/>
      {/each}
    </g>
  {/if}
  {#if coat>0}
    <g opacity={coat}>
      <path d={edge} fill={`hsl(${mix(46,34,cooked)} ${mix(86,71,cooked)}% ${mix(65,58,cooked)}%)`} fill-opacity={.66+.34*cooked} stroke={cooked>.45 ? '#9a612e' : '#d09c3b'} stroke-width={2.8+1.6*cooked}/>
      <path d="M-36 -6Q-10 -5 5 -14T42 -22 M-22 0Q-7 -1 9 6T52 10 M3 15Q19 22 40 22" fill="none" stroke={cooked>.5 ? '#eec578' : '#ffe9a1'} stroke-width="2.5" opacity={.9-.38*cooked}/>
      <g transform="translate(13 -1) scale({second ? -1 : 1} 1)">
        {#each flecks as f (f.i)}
          <g transform="translate({f.x*35} {f.y*20}) rotate({f.angle})">
            {#if f.i%4===0}<ellipse rx="1.9" ry=".9" fill="#ebcd8a" stroke="none"/>
            {:else}<path d="M-4 -.6q1.6 -2.6 4 -1.5l4 1.1q1.5 2 -1.6 2.2l-3.9 .1Z" fill={f.i%3 ? '#aa652e' : '#834e2b'} stroke="none" opacity={cooked*(f.i%3 ? .74 : .9)}/>{/if}
          </g>
        {/each}
      </g>
      <path d="M-28 -13q6 -3 10 -3 M15 -23q7 -3 12 -3 M44 17l6 -3" fill="none" stroke="#fff0bd" stroke-width="2.2" opacity={1-.85*cooked}/>
    </g>
  {/if}
  {@render stalk()}
{/snippet}

{#snippet eggDish(level: number, beaten: number, swirl = 0)}
  <g transform="scale(1 .78)">{@render tin()}</g>
  {#if level>0}
    {@const r = Math.sqrt(level)}
    <g transform="translate({-21*(1-level)} 0) scale({r})">
      <ellipse rx="90" ry="22.8" fill={`hsl(${mix(47,44,beaten)} ${mix(45,88,beaten)}% ${mix(82,64,beaten)}%)`} stroke="#c2ab71" stroke-width="1.2"/>
      <path d="M-70 -7q12 -7 33 -9m66 32q17 -1 27 -6" stroke="#fff0bb" fill="none" stroke-width="1.7"/>
      {#if swirl>0 && swirl<1}<path d="M-52 -1Q-41 -16 2 -14T56 3Q40 15 0 11T-24 -2Q-13 -6 5 -1" fill="none" stroke="#fff1bb" stroke-width="2.2" opacity={arc(swirl)} transform="translate({3*Math.sin(swirl*25)} 0)"/>{/if}
      {#if beaten>0}<g fill="#fbe3a2" stroke="#d5ac55" stroke-width=".7" opacity={ease(beaten,.18,1)}>{#each foam as b (b.i)}<ellipse cx={b.x*80} cy={b.y*18} rx={1+b.i%3*.65} ry={.65+b.i%3*.28}/>{/each}</g>{/if}
    </g>
  {/if}
{/snippet}
