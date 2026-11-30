<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, zucchini, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { whole, shower, towel, pepperInterior } from './RatatouilleFood.svelte';
  import { leaf, core } from './StuffedPepperFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const washed = [[99,91],[110,119],[120,146],[211,101],[219,139]];
  const order = [0,1,2,4,3];
  function pass(t:number) {
    const n=Math.min(3,Math.floor(t*4)), f=ease(t*4-n);
    const a=washed[order[n]], b=washed[order[n+1]];
    return [mix(a[0],b[0],f),mix(a[1],b[1],f)];
  }
  const widths=[-52,-38,-25,-11,3,17,31,49];
  const needles=Array.from({length:18},(_,i)=>({x:-36+4.4*Math.floor(i/2),y:i%2 ? -7 : 0,a:i%2 ? -36 : 35}));
</script>

{#snippet herbs(strip:number)}
  <g transform="translate(0 11)">
    {#each [-34,-15,5,24] as x,i (x)}
      <g transform="translate({x} 1) rotate({(i-2)*18})">
        <path d="M-7 12 q4 -4 9 -15 m-6 10 -7 -8 m9 2 7 -6" stroke="#5d8747" fill="none" stroke-width="1.7" />
        <g transform="translate(-10 -2) scale(.8)">{@render leaf()}</g><g transform="translate(2 -6) rotate(-23)">{@render leaf()}</g><g transform="translate(8 0) rotate(25) scale(.72)">{@render leaf()}</g>
      </g>
    {/each}
  </g>
  {#each [0,1] as r (r)}
    <g transform="translate({r*26-5} {-14+5*r}) rotate({r*7-4})">
      {#each needles as n,i (n)}
        <path transform="translate({n.x+(i%3-1)*3*strip} {n.y-(1-strip)*5+(i%2?2:6)*strip}) rotate({n.a+(i%4-2)*15*strip})" d="M-1 0 Q2 -2 9 -1 Q5 1 0 1Z" fill="#608668" stroke="#3f624a" stroke-width=".7" />
      {/each}
    </g>
  {/each}
{/snippet}

{#if step === 1}
  {@const wash=part(p,.035,.43)}
  {@const dry=part(p,.51,.90)}
  {@const spout=pass(wash)}
  {@const cloth=pass(dry)}
  <g transform="translate(0 -200) scale(1 2)">{@render basin()}</g>
  {#each washed as xy,i (xy)}
    {@const at=order.indexOf(i)}
    {@const wet=ease(p,.02,.08)*ease(wash*4+.55,at,at+.55)*(1-ease(p,.48,.54)*ease(dry*4+.55,at,at+.55))}
    <g transform="translate({xy[0]} {xy[1]}) rotate({i<3?-4+i*3:9-i*3}) scale({i<3?.94:.65})">
      {@render whole(i<3?'zucchini':'pepper',1)}
      <path d="M-14 -4 q-4 5 -1 6 q4 0 1 -6Z M8 0 q-4 6 0 6 q3 -1 0 -6Z M20 -6 q-4 5 -1 5 q4 1 1 -5Z" fill="#c1e6e8" stroke="#6599a2" stroke-width="1" opacity={wet} />
    </g>
  {/each}
  {#if p<.48}<g opacity={1-ease(p,.42,.48)}>{@render shower(spout[0]+3,spout[1]-62,52,ease(p,.01,.05)-ease(p,.42,.46))}</g>{/if}
  {#if p>.45}<g transform="translate({cloth[0]+9*Math.sin(dry*24)} {cloth[1]-31*(1-ease(p,.45,.52))-42*ease(p,.91,.99)}) rotate({-5+8*Math.sin(dry*18)}) scale(.62 .84)" opacity={ease(p,.45,.51)-ease(p,.93,1)}>{@render towel(dry)}</g>{/if}
{:else if step === 2}
  {@render board()}
  {@const cuts=part(p,.03,.95)*6}
  {@const k=Math.min(5,Math.floor(cuts))}
  {@const f=cuts-k}
  {#each [0,1,2] as i (i)}
    {@const left=ease(cuts,2*i+.54,2*i+.91)}
    {@const right=ease(cuts,2*i+1.54,2*i+1.91)}
    <g transform="translate({104+i*7} {92+i*32})">
      {#each [0,1,2] as s (s)}
        {@const x=[-11,9,85][s]}
        <clipPath id="{id}-trim{i}-{s}"><rect {x} y="-17" width={[20,76,15][s]} height="34" /></clipPath>
        <g transform="translate({s===0?-17*left:s===2?16*right:0} {s===0?2*left:s===2?5*right:0})"><g clip-path="url(#{id}-trim{i}-{s})">{@render zucchini()}</g></g>
      {/each}
      <ellipse cx="9" rx={1.9*left} ry="6.4" fill="#d5e4ad" stroke="#6e8d59" stroke-width={left} /><ellipse cx="85" rx={1.9*right} ry="9.8" fill="#d5e4ad" stroke="#6e8d59" stroke-width={right} />
    </g>
  {/each}
  {#if p<.995}
    {@const xy=(n:number)=>[104+Math.floor(n/2)*7+(n%2?85:9),92+Math.floor(n/2)*32+(n%2?10:7)]}
    {@const advance=ease(f,.79,1)}
    {@const down=ease(f,.02,.54)-ease(f,.59,.79)}
    <g opacity={1-ease(p,.95,.995)}><ChefKnife transform="translate({mix(xy(k)[0],xy(Math.min(k+1,5))[0],advance)} {mix(xy(k)[1],xy(Math.min(k+1,5))[1],advance)-23*(1-down)}) rotate(-104) scale(.53) translate(48 22)" /></g>
  {/if}
{:else if step === 3}
  {@render board()}
  {#each [0,1] as i (i)}
    {@const t=part(p*2-i)}
    {@const split=ease(t,.25,.42)}
    <g transform="translate({98+120*i} 121) scale(.89)">
      {#each [-1,1] as side,h (side)}
        {@const cut=part(t,.43+.24*h,.62+.24*h)}
        {@const lift=ease(cut,.58,.94)}
        <g transform="translate(0 {side*25*split})">
          {#if split<1}<clipPath id="{id}-pep{i}-{h}"><rect x="-54" y={h?0:-35} width="109" height="35" /></clipPath><g opacity={1-split} clip-path="url(#{id}-pep{i}-{h})">{@render whole('pepper',1)}</g>{/if}
          {#if split>0}<g opacity={split} transform="scale(.87 .63)">{@render pepperInterior(id,1,1)}</g>
            {#if cut<1}<g opacity={split*(1-ease(cut,.86,1))} transform="translate({-12*lift} {side*41*lift}) rotate({-side*12*lift}) scale(.84 .63)">{@render core()}</g>{/if}
          {/if}
          {#if cut>0 && cut<1}<ChefKnife transform="translate({mix(6,-33,ease(cut,.08,.68))} {-3+3*Math.sin(cut*Math.PI)-16*(1-ease(cut,0,.1))-17*lift}) rotate(-22) scale(.51) translate(48 22)" />{/if}
        </g>
      {/each}
      {#if p*2>=i && t<.32}<ChefKnife transform="translate({(i?-1:1)*mix(-46,49,ease(t,.04,.25))} {-27*(1-ease(t,0,.04))-34*ease(t,.25,.32)}) scale({i?-.65:.65} .65) translate(48 22)" />{/if}
    </g>
  {/each}
{:else if step === 4}
  {#each [0,1] as i (i)}<g transform="translate({i?99:-8} {i?61:-13}) scale(.62)"><OnionPrep action="peel" progress={part(p*2-i)} /></g>{/each}
{:else if step === 15}
  {@render board()}
  {@const strip=ease(p,.015,.19)}
  {@const t=part(p,.22,.95)*6}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  <g transform="translate(152 123) scale(1.42)">
    {#each [0,1] as r (r)}<path transform="translate({-5+26*r+(r+1)*6*strip} {-20+5*r-7*strip}) rotate({r*7-4})" d="M-40 1 Q-14 -4 9 0" fill="none" stroke="#887554" stroke-width="1.6" />{/each}
    {#each widths.slice(1) as xx,i (xx)}
      {@const released=t>=Math.min(i,5)+.57}
      {@const move=ease(t,Math.min(i,5)+.57,Math.min(i,5)+.94)}
      <clipPath id="{id}-herb{i}"><rect x={widths[i]} y="-35" width={xx-widths[i]} height="70" /></clipPath>
      {#if !released}<g clip-path="url(#{id}-herb{i})">{@render herbs(strip)}</g>
      {:else}
        {#each [-2,-1,0,1,2] as r (r)}
          <g transform="translate({xx-8+(i-3)*3.2*move+(r%2)*2} {r*6.6+(r%2)*move}) rotate({r*27+i*21})">
            {#if r<0}<path d="M-4 -1 L0 -1.6 3 .6 -.7 1.2Z" fill="#597d58" stroke="#46664a" stroke-width=".7" />
            {:else}<path d="m-4 -1 2 -3 4 2 2 2 -2.5 2L-3 2Z" fill={r%2?'#76a656':'#4d8845'} stroke="#3d6940" stroke-width=".7" />{/if}
          </g>
        {/each}
      {/if}
    {/each}
    {#if p>.18 && p<.995}<g opacity={ease(p,.18,.22)-ease(p,.95,.995)}><ChefKnife transform="translate({mix(widths[k+1],widths[Math.min(6,k+2)],ease(f,.84,1))} {-13+35*(ease(f,.04,.57)-ease(f,.61,.84))}) rotate(-104) scale(.50) translate(48 22)" /></g>{/if}
  </g>
{/if}
