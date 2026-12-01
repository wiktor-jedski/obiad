<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { pot, stream } from './OssobucoFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { saladBit } from './TunaNicoiseFood.svelte';
  import { bread } from './BreadOmeletteFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { beef, beefBit, parsley, peppers, topping, cookedSurface, soupColor, vegetable } from './TraditionalCroatianGoulashFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const salad=sites(16);
  const morsels=sites(22);
  const turn=$derived(ease(p,.018,.20));
  const hero=$derived(ease(p,.76,.95));
  const px=$derived(mix(160,77,turn)-182*hero);
  const py=$derived(mix(93,100,turn));
  const ps=$derived(mix(1,.52,turn));
  const bx=$derived(mix(407,225,turn)-111*hero);
  const by=$derived(129-9*hero);
  const bs=$derived(.94+.26*hero);
  const batches=$derived(2*part(p,.206,.755));
  const batch=$derived(Math.min(1,Math.floor(batches)));
  const f=$derived(batches-batch);
  const lift=$derived(ease(f,.21,.55));
  const slip=$derived(part(f,.63,.77));
  const drained=$derived(ease(f,.58,.82));
  const scoop=$derived(batch+Number(f>=.20));
  const fill=$derived((batch+drained)/2);
  const sx=$derived(px+ps*(beef[7+batch][0]-160));
  const sy=$derived(py+ps*(beef[7+batch][1]-93));
  const lx=$derived(mix(sx,bx-16,lift));
  const ly=$derived(mix(sy,by-34,lift)-29*Math.sin(Math.PI*lift)-18*(1-ease(f,.015,.17))-18*ease(f,.84,1));
</script>

{#snippet sprinkle()}
  {@const zoom=ease(p,.01,.17)}
  {@const green=part(p,.16,.60)}
  {@const red=part(p,.61,.955)}
  <g transform="translate({mix(197.42,160,zoom)} {mix(99.21,93,zoom)}) scale({mix(1,1/.77,zoom)}) translate(-197.42 -99.21)">
    <g transform="translate(14 0)">{@render counterBase(1,0)}
      <g transform={panToCounter(1)}><g transform="translate(132 0)">{@render pot('#897561')}{@render cookedSurface(1,1)}
        <g transform="translate(155 81) scale(.83)">{@render steam(p,.19)}</g>
      </g></g>
    </g>
  </g>
  {#each [false,true] as chilli (chilli)}
    {@const t=chilli?red:green}
    {@const x=chilli?186:141}
    {@const y=53+8*ease(t,.04,.24)}
    {@const rim=chilli?34:37}
    {#if p>=(chilli?.57:.105)}
      <g transform="translate({-166*(1-ease(p,chilli?.57:.105,chilli?.61:.16))} 0)">
        {#if t<1}<g transform={tipPose(t,x,y,rim,67)}>{@render plate()}</g>{/if}
        {#if chilli}
          {#each peppers as a,i (a)}
            <g transform={feedPose(t,x,y,rim,i-1,i%2-.5,i/2,a[0],a[1])}><g transform="rotate({a[2]})">{@render topping(i,true)}</g></g>
          {/each}
        {:else}
          {#each parsley as s (s.i)}
            <g transform={feedPose(t,x,y,rim,s.x,s.y,s.i/(parsley.length-1),160+80*s.x,91+18*s.y)}><g transform="rotate({s.angle}) scale(.84)">{@render topping(s.i,false)}</g></g>
          {/each}
        {/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet sides()}
  {@const set=ease(p,.765,.977)}
  <g transform="translate({mix(399,247,set)} {69-7*Math.sin(Math.PI*set)}) scale(.81)">
    {@render bowl()}
    {#each salad as s (s.i)}
      <g transform="translate({53*s.x} {13*s.y-7}) rotate({s.angle*1.25}) scale(1.05)">
        {@render saladBit(s.i%4===0?'onion':'spinach',s.i)}
        {#if s.i%3===0}<path d="M-6 .1 q2 -2 5 -2 M3 .5 l1.6 -.7" stroke="#edcb77" fill="none" stroke-width="1.7"/>{/if}
        <circle cx="2" cy="1.2" r=".92" fill="#544533" stroke="none"/>
      </g>
    {/each}
  </g>
  <g transform="translate({mix(410,242,set)} {145+4*(1-set)}) rotate(-7) scale(.88)">
    {@render plate()}
    {#each [-1,0,1] as i (i)}
      <g transform="translate({i*20} {i*3-5}) rotate({-17+i*4}) scale(.80 .86)">{@render bread()}</g>
    {/each}
  </g>
{/snippet}
{#snippet serve()}
  <g transform="translate({px} {py}) scale({ps}) translate(-160 -93)">
    {@render pot('#897561')}{@render cookedSurface(1-.12*fill,1,scoop,true)}
    <g transform="translate(153 78)">{@render steam(p,.20)}</g>
  </g>
  <g transform="translate({bx} {by}) scale({bs})">
    {@render bowl()}
    {#if fill>0}
      <g transform="translate({-16*(1-Math.sqrt(fill))} 0) scale({Math.sqrt(fill)})"><ellipse rx="64" ry="13.7" fill={soupColor} stroke="#aa6945" stroke-width="1"/>
        <path d="M-52 -1 q5 -2.5 10 -3 M26 6.7 q8 1 16 -1" stroke="#d9986a" stroke-width="1.4" fill="none"/>
      </g>
      {#each morsels as m (m.i)}
        {#if fill>(m.i+.5)/morsels.length}<g transform="translate({-13*(1-fill)+55*m.x*Math.sqrt(fill)} {11*m.y*Math.sqrt(fill)}) rotate({m.angle}) scale(.70)">
          {#if m.i%4===0}{@render topping(m.i,false)}{:else}{@render vegetable(m.i,1)}{/if}
        </g>{/if}
      {/each}
      {#if fill>.83}<g transform="translate(37 1) rotate(-17) scale(.82)">{@render topping(1,true)}</g>{/if}
    {/if}
    {#each [0,1] as n (n)}
      {#if batches>=n+.77}<g transform="translate({n?13:-21} {n?2:-2}) rotate({n?5:-8}) scale(.82 .67)">{@render beefBit(1,1,.75,1)}</g>{/if}
    {/each}
    <g transform="translate(3 -10) scale(.69)">{@render steam(p,fill*.34)}</g>
  </g>
  {#if batches>0 && batches<2}
    {@const level=ease(f,.16,.23)*(1-drained)}
    {@const angle=36*ease(f,.53,.73)}
    {@const flow=ease(f,.58,.64)-ease(f,.76,.83)}
    <g opacity={ease(f,.015,.10)-ease(f,.88,.99)}>
      {#if flow>0}{@render stream(lx+8,ly+5,bx-12,by,soupColor,4.3,flow)}{/if}
      <g transform="translate({lx} {ly}) rotate({angle}) scale(1.16) translate(11 1)"><KitchenLadle full={level} liquid={soupColor}/></g>
      {#if f>=.20 && f<.77}
        <g transform="translate({mix(lx,bx+bs*(batch?13:-21),slip)} {mix(ly-4,by+bs*(batch?2:-2),slip*slip)}) rotate({(batch?5:-8)*slip}) scale({mix(ps*beef[7+batch][2],.82*bs,slip)} {mix(.83*ps*beef[7+batch][2],.67*bs,slip)})">{@render beefBit(1,1,.75,1)}</g>
      {/if}
    </g>
  {/if}
  {#if p>.76}{@render sides()}{/if}
{/snippet}
{#if step===18}{@render sprinkle()}{:else if step===19}{@render serve()}{/if}
