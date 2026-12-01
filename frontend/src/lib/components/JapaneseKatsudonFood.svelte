<svelte:options namespace="svg" />
<script module lang="ts">
  import Cutlet from './TonkatsuPorkCutlet.svelte';
  import { strip, strips, sites } from './MejadraKitchen.svelte';
  import { bowl, ease } from './ZucchiniKitchen.svelte';
  export { cutletDefs, onionBed, liquid, egg, filling, mixingBowl, shoot };
  export const broth = '#9b6239';
  export const beaten = '#e7b648';
  const edges = [-36,-22,-11,0,11,22,36];
  export const porkCuts = edges.slice(1,-1);
  const bands = edges.slice(0,-1);
  const spots = sites(31);
</script>

{#snippet cutletDefs(id:string, time=porkCuts.length)}
  {@const done = Math.min(porkCuts.length,Math.floor(time+.48))}
  <defs>
    <g id="{id}-whole"><Cutlet coating={3} brown={1} /></g>
    <mask id="{id}-meat" style="mask-type:alpha" maskUnits="userSpaceOnUse" x="-38" y="-24" width="76" height="52"><use href="#{id}-whole" /></mask>
    <g id="{id}-cutlet">
      {#each bands as left,i (left)}
        {#if i<=done}
          {@const detached = i<done}
          {@const right = detached ? edges[i+1] : edges[edges.length-1]}
          {@const gap = detached ? 1.5*(Math.floor(time)-i+ease(time%1,.52,.80)) : 0}
          <clipPath id="{id}-cut{i}"><rect x={left} y="-25" width={right-left} height="54" /></clipPath>
          <g transform="translate({-gap} 0)"><g clip-path="url(#{id}-cut{i})">
            <use href="#{id}-whole" />
            <g mask="url(#{id}-meat)" fill="none">
              {#if detached}
                <path d="M{right-1.6} -22V26" stroke="#ebcfb5" stroke-width="3.4" />
                <path d="M{right-1.9} -12v4m.5 3-.5 4m.4 3-.6 5" stroke="#fff0db" stroke-width=".91" />
              {/if}
              {#if i>0}<path d="M{left+.45} -22V27" stroke="#dec2a9" stroke-width="1" />{/if}
            </g>
          </g></g>
        {/if}
      {/each}
    </g>
  </defs>
{/snippet}

{#snippet onionBed()}
  {#each strips as s (s.i)}
    <g transform="translate({77*s.x} {23*s.y}) rotate({s.angle/2}) scale(.83 .68)">{@render strip(s.i,1)}</g>
  {/each}
{/snippet}

<!-- The first pool is centred beneath the lip. It expands under the cutlet, bounded by the skillet. -->
{#snippet liquid(amount:number, reduced:number)}
  {#if amount>0}
    {@const r = Math.sqrt(amount)}
    <g transform="translate({-74*(1-r)} 0) scale({r})">
      <ellipse rx={91-5*reduced} ry={28.7-2.8*reduced} fill="hsl({32-4*reduced} 48% {48-9*reduced}%)" stroke="#926238" stroke-width="1.3" />
      <path d="M-79 -6q9 -7 25 -10 M24 22q20 -1 33 -6 M60 -13l9 3" fill="none" stroke={reduced>.5?'#ce9353':'#dcad6d'} stroke-width={1.2+reduced} />
    </g>
  {/if}
{/snippet}

{#snippet egg(amount:number, set:number, t:number)}
  {#if amount>0}
    {@const r = Math.sqrt(amount)}
    <g transform="translate({-74*(1-r)} 0) scale({r})">
      <path d="M-88 -1Q-88 -12 -60 -19Q-38 -26 -8 -24Q20 -28 44 -21Q70 -19 82 -10Q94 -.5 84 7Q66 19 41 21Q19 27 -3 24Q-27 28 -46 21Q-72 18 -83 10Q-89 6 -88 -1Z" fill={`hsl(${42+4*set} 79% ${58+15*set}%)`} fill-opacity={.89+.10*set} stroke="#bb9041" stroke-width="1.15" />
      {#each spots as s (s.i)}
        <g transform="translate({80*s.x+1.4*(1-set)*Math.sin(10*t+s.i)} {22*s.y}) rotate({s.angle*.22}) scale({.72+.1*(s.i%3)})">
          <path d="M-8 1q2 -3.2 6 -2.3q3.5 .8 6 -1.6q2 -1.1 3.8 .8q-.1 2.4 -3.4 3.4q-3 .8 -6 .1q-3.6 -1.2 -6.4 -.4Z" fill={s.i%3?'#fff1c1':'#e5a545'} stroke="none" opacity={.13+.84*set} />
          {#if s.i%3===0}<path d="M-5 2q3 -1.3 7 -1.1" fill="none" stroke="#fff3aa" stroke-width="1.3" opacity={.8-.4*set} />{/if}
        </g>
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet filling(id:string)}
  {@render liquid(1,1)}{@render egg(1,1,1)}
  <g opacity=".77">{@render onionBed()}</g>
  <g transform="translate(5 -2) scale(1.38 .99)"><use href="#{id}-cutlet" /></g>
{/snippet}

{#snippet mixingBowl(color:string, amount:number, tip=0)}
  {@render bowl()}
  {#if amount>0}
    {@const r=Math.sqrt(amount)}
    <g transform="translate({-63*(1-r)*tip} {5*(1-amount)*(1-tip)}) scale({r})">
      <ellipse rx="63" ry="13" fill={color} stroke="none" />
      <path d="M-46 1q7 -4 17 -4m49 10q8 -.4 14 -2" fill="none" stroke="#ffedbf" stroke-width="1.6" opacity=".75" />
    </g>
  {/if}
{/snippet}

{#snippet shoot(i:number)}
  <path d="M-3.3 -1.5l5.8 -.5l.8 2.8l-5.8 .65Z" fill={i%2?'#548c4d':'#699e54'} stroke="#355f3e" stroke-width=".8" />
  <ellipse cx="2.75" cy="-.5" rx=".8" ry="1.4" transform="rotate(-10 2.75 -.5)" fill="#abd47f" stroke="#4a7349" stroke-width=".5" />
{/snippet}
