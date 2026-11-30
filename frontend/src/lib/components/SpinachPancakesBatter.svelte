<svelte:options namespace="svg" />

<script module lang="ts">
  import { jug } from './AjiFood.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { shells, eggContents } from './CrackedEgg.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { timer } from './PadThai.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';

  const leaves = [[-6,23,9],[7,19,-48],[-10,9,38],[10,5,20],[-4,-3,-9],[8,-13,-45],[-8,-18,28]];
  const grains = Array.from({length:18}, (_, i) => ({i, x:Math.cos(i*2.4), y:Math.sin(i*2.4)}));
  const pinch = grains.slice(0,7);
  const eggs = [{x:143, y:31, dx:-8, start:.065},{x:175, y:26, dx:10, start:.133}];
  export const batterColor = '#91b75c';
  export { greenJug };
  const surface = (level:number) => 31-56*level;
</script>

<script lang="ts">
  let { step, progress:p }: {step:number;progress:number} = $props();
  const id = $props.id();
  const milk = $derived(step===3 ? ease(p,.11,.34) : 1);
  const water = $derived(step===4 ? ease(p,.26,.34) : 0);
  const flour = $derived(step===4 ? ease(p,.432,.518) : 0);
  const blend = $derived(step===3 ? ease(p,.53,.90) : step===4 ? ease(p,.82,.96) : 1);
  const close = $derived(step===3 ? ease(p,.41,.515) : step===4 ? 1-ease(p,0,.065)+ease(p,.755,.815) : step===7 ? 1-ease(p,.02,.17) : 1);
  const run = $derived(step===3 ? ease(p,.515,.59)-ease(p,.865,.947) : step===4 ? ease(p,.815,.85)-ease(p,.94,.985) : 0);
  const stir = $derived(step===7 ? part(p,.27,.83) : 0);
  const phase = $derived(step===7 ? 6*Math.PI*stir : 9*Math.PI*blend);
  const level = $derived(step===3 ? .49*milk : step===4 ? .49+.11*ease(p,.13,.245)+.14*water+.22*flour : .96);
  const y = $derived(surface(level));
  const color = $derived(step===3 ? `hsl(${65+33*blend} ${37+7*blend}% ${93-49*blend}%)` : step===4 ? `hsl(${98-13*blend} ${44-5*blend}% ${44+10*blend}%)` : batterColor);
</script>

{#snippet greenJug(amount:number, fill:string, movement=0, angle=0)}
  {@render jug(0,0,0)}
  {#if amount>0}
    {@const h = surface(amount)}
    {@const left = -17-10*amount}
    {@const right = 20+4.4*amount}
    <path d="M{left} {h} Q-5 {h-6} {right} {h} L20 31 Q5 37 -17 33Z" fill={fill} stroke="none" />
    <ellipse cx={(left+right)/2} cy={h} rx={(right-left)/2} ry="3.8" fill={fill} stroke="#f0efd4" stroke-opacity=".61" stroke-width="1.1" />
    <g opacity={movement} fill="none" stroke="#e1e9b4" stroke-width="1.5">
      <path d="M-15 {h+1} q9 5 26 -1 m-18 6 q6 2 14 -.5" transform="translate({Math.sin(angle)*2} 0)" />
    </g>
    <path d="M-18 11l2 13m31 -36h6m-7 9h6m-6 9h5" fill="none" stroke="#f5f8e1" stroke-width="1.3" opacity=".77" />
  {/if}
{/snippet}

{#snippet liquidPour(t:number, fill:string, amount:number)}
  {@const tip = ease(t,0,.21)-ease(t,.76,.98)}
  {@const lip = mix(216,157,tip)}
  {@const head = part(t,.21,.27)}
  {@const tail = part(t,.69,.76)}
  <g transform="translate({lip} 51) rotate({-64*tip}) scale(.72) translate(27 25)" opacity={1-ease(t,.83,1)}>
    {@render measuringCup(amount*(1-ease(t,.21,.69)),fill)}
  </g>
  {#if head>tail}
    <path d="M157 51 Q154 61 154 {102+y}" fill="none" stroke={fill} stroke-width="4.3" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
  {/if}
{/snippet}

{#snippet flourPour(t:number)}
  {@const tip = ease(t,.035,.28)-ease(t,.78,1)}
  {@const used = ease(t,.25,.78)}
  <g transform="translate({164+41*(1-tip)} 52) rotate({-52*tip}) scale(.41) translate(68 0)" opacity={ease(t,0,.115)-ease(t,.85,1)}>
    {@render bowl()}
    {#if used<1}<g transform="scale({1-used*.72} {1-used})"><path d="M-60 2 Q-56 -4 -40 -6 Q-25 -9 -14 -20 Q-4 -28 6 -23 Q17 -13 26 -11 Q50 -7 60 2 Q15 15 -60 2Z" fill="#f1e4c3" stroke="#cabb9a" stroke-width="1.8" /><path d="m-15 -12 12 -9 12 11" fill="none" stroke="#fff6df" stroke-width="3" /></g>{/if}
  </g>
  {#each grains as g (g.i)}
    {@const drop = part(t,.245+.024*g.i,.43+.024*g.i)}
    {#if drop>0 && drop<1}<ellipse cx={mix(164,159,drop)+g.x*(1+4*drop)} cy={52+(50+y)*drop*drop} rx="2.6" ry="2.9" fill="#f1e4c3" stroke="#d5c7aa" stroke-width=".65" />{/if}
  {/each}
{/snippet}

{#snippet sweetSpoon(t:number)}
  {@const tilt = ease(t,.19,.47)-ease(t,.76,.97)}
  {@const sugar = ease(t,.38,.69)}
  <g opacity={ease(t,0,.15)-ease(t,.82,1)}>
    <g transform="translate(68 120) rotate(-6)">
      <path d="M-19 -28h36l2 51h-39Z" fill="#e9d8b8" stroke="#96764e" stroke-width="1.6" />
      <path d="M-19 -22h35m-35 40h36" fill="none" stroke="#bf9261" stroke-width="2" />
      <path d="M-13 12Q4 6 13 -15Q10 1 -11 15Z" fill="#79553c" stroke="#67452f" stroke-width="1" />
      <g transform="translate(-5 -6)">{#each [0,72,144,216,288] as a (a)}<ellipse cy="-4.5" rx="3.6" ry="5.1" transform="rotate({a})" fill="#fff5cf" stroke="#c9b57e" stroke-width=".8" />{/each}<circle r="2.6" fill="#d5aa4a" stroke="none" /></g>
    </g>
    <g transform="translate({mix(94,147,ease(t,0,.32))} {mix(86,51,ease(t,0,.32))}) rotate({20-47*tilt}) scale(.65)">
      {@render spoon()}
      {#if sugar<1}<path d="M-13 2q2 -8 12 -8q8 -1 13 3q-10 8 -25 5Z" fill="#fff5d5" stroke="#cdbb95" stroke-width="1" transform="scale({1-sugar})" />{/if}
    </g>
  </g>
  {#each grains as g (g.i)}
    {@const f = part(t,.39+.013*g.i,.65+.013*g.i)}
    {#if f>0 && f<1}<circle cx={142+g.x*3+f*7} cy={54+(48+y)*f*f} r="1.2" fill="#fff5d5" stroke="#d8c49a" stroke-width=".5" />{/if}
  {/each}
{/snippet}

<defs><clipPath id="{id}-inside"><path d="M-38 -44 H28 L21 32 Q4 38 -18 33 L-28 -31Z" /></clipPath></defs>
<g transform="translate(158 102)">
  <path d="M-27 37h55l13 35q2 9 -7 10h-70q-9 -1 -7 -10Z" fill="#7e9c98" />
  <path d="M-38 70h75l-2 7h-72Z" fill="#556e6a" stroke="none" />
  <circle cx="-2" cy="58" r="9" fill="#e2d9bf" /><path d="M-2 57l{run*4} -5" stroke="#58655f" stroke-width="2.4" />
  <circle cx="21" cy="59" r="2.5" fill={run>.05?'#efc267':'#5d6e65'} stroke="none" />
  <g transform="translate({run*1.2*Math.sin(phase*4)} 0)">
    {@render greenJug(level,color,run+Math.sin(Math.PI*stir),phase)}
    <g clip-path="url(#{id}-inside)">
      {#if step===3 && blend<1}
        {#each leaves as l,i (l)}
          <g transform="translate({l[0]*Math.cos(phase)+1.4*run} {mix(l[1],22,blend)+2*run*Math.sin(i+phase)}) rotate({l[2]+phase*8}) scale({(.82+.07*(i%3))*(1-blend)})">{@render spinach(0)}</g>
        {/each}
      {:else if step===4 && blend<1}
        {#each eggs as e (e)}
          {#if p>=e.start+.103}<g transform="translate({e.dx*Math.cos(phase)} {mix(y+8,26,blend)}) rotate({phase*3}) scale({.55*(1-blend)})">{@render eggContents()}</g>{/if}
        {/each}
        {#if flour>0}
          <g transform="translate(4 {y+1+blend*11}) scale({flour*(1-blend)})">
            <path d="M-24 0q5 -5 11 -7q5 -5 10 -4q9 -5 12 1q7 1 11 8q-16 7 -44 2Z" fill="#f1e4c3" stroke="#c3b698" stroke-width="1" />
          </g>
        {/if}
      {/if}
      {#if step===4 || step===5}
        {@const foam = step===4 ? ease(p,.79,.92) : 1-ease(p,.08,.91)}
        {#each grains as g (g.i)}<ellipse cx={-1+g.x*17} cy={y+g.y*(g.i%2?2:1.2)} rx={foam*(.8+g.i%3*.45)} ry={foam*(.65+g.i%2*.27)} fill="#d0df99" stroke="none" />{/each}
      {/if}
    </g>
  </g>
  {#if close>0}
    <g transform="translate({-84*(1-close)} {-24*(1-close)-16*Math.sin(Math.PI*close)}) rotate({-14*(1-close)})" opacity={ease(close,0,.31)}>
      <path d="M-39 -46q33 -8 70 0l-2 6q-35 -4 -65 0Z" fill="#505c5b" /><path d="M-12 -49v-7q12 -4 23 0v7Z" fill="#7a8b87" />
    </g>
  {/if}
</g>

{#if step===3 && p<.45}
  {@render liquidPour(part(p,0,.45),'#f8f2dd',.94)}
{:else if step===4}
  {#each eggs as e (e)}
    {@const ep = part(p,e.start,e.start+.16)}
    {@const fall = ease(p,e.start+.041,e.start+.103)}
    {#if p>=e.start && ep<1}<g transform="translate({e.x} {e.y+24*ease(ep,.63,.93)}) scale(.61) translate(-179 -58)">{@render shells(ep)}</g>{/if}
    {#if fall>0 && fall<1}<g transform="translate({mix(e.x,158+e.dx,fall)} {mix(e.y,102+y+8,fall*fall)}) scale({.42+.13*fall} {.64-.09*fall})">{@render eggContents()}</g>{/if}
  {/each}
  {#if p>.216 && p<.38}{@render liquidPour(part(p,.216,.38),'#b3d8d8',.59)}{/if}
  {#if p>.38 && p<.535}{@render flourPour(part(p,.38,.535))}{/if}
  {#if p>.535 && p<.615}
    {@const t = part(p,.535,.615)}
    {@render salt(156,35,t)}
    {#each pinch as g (g.i)}
      {@const f = part(t,.20+.053*g.i,.52+.053*g.i)}
      {#if f>0 && f<1}<circle cx={154+g.x*4} cy={37+45*f*f} r="1" fill="#fff8df" stroke="#aaac91" stroke-width=".5" />{/if}
    {/each}
  {/if}
  {#if p>.615 && p<.765}{@render sweetSpoon(part(p,.615,.765))}{/if}
{:else if step===5}
  <g transform="translate(28 32) scale(1.08)">{@render timer('15 min',ease(p,.03,.94))}</g>
{:else if step===7}
  {@const down = ease(p,.17,.29)-ease(p,.83,.97)}
  {@const cx = 155+14*Math.sin(phase)}
  {@const cy = 102+y-30*(1-down)+2.5*Math.cos(phase)}
  {#if down>0}<g opacity={ease(down,0,.3)}><WoodenSpoon x={cx+24*(1-down)} y={cy} angle={27+9*Math.sin(phase)+32*(1-down)} /></g>{/if}
  {#if stir>0 && stir<1}<path d="M{cx-8} {cy+2}q7 3 14 0" stroke="#b2cf7d" stroke-width="2.8" fill="none" />{/if}
{/if}
