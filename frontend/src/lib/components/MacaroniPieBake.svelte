<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { steam } from './PierogiFood.svelte';
  import { tin } from './RadishPieFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { pasta, pats, reserved, topping, pot, elbow, cheddar, crumb, custard } from './MacaroniPieFood.svelte';

  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const sorted=[...pasta].sort((a,b)=>a.x-b.x);
  const loads=Array.from({length:4},(_,j)=>sorted.slice(j*10,(j+1)*10));
  const centers=loads.map(bits=>bits.reduce((sum,s)=>sum+s.x,0)/bits.length);
  const dots=[...pats].sort((a,b)=>a[0]-b[0]);
  const cheeseSites=[...reserved].sort((a,b)=>a.x-b.x);
  const toasted=topping.filter(s=>s.i%4===0);
  const shadow='#958268';
  const px=71, py=110, dx=214, dy=130, ps=.72, ds=.91;
  const assembly=$derived(4*part(p,.016,.977));
  const current=$derived(Math.min(3,Math.floor(assembly)));
  const f=$derived(assembly-current);
  const dip=$derived(ease(f,.015,.19));
  const lift=$derived(ease(f,.24,.63));
  const retreat=$derived(ease(f,.80,.99));
  const sx=$derived(mix(mix(116,px+centers[current]*36,dip),dx+centers[current]*68,lift)*(1-retreat)+116*retreat);
  const sy=$derived(mix(mix(75,py,dip),dy-28,lift)-30*Math.sin(Math.PI*lift)-27*retreat);
</script>

{#snippet dish()}
  {@render tin()}
  <ellipse rx="92" ry="31" fill="#cfc8a0" stroke="none" />
  <path d="M-76 -7 Q-52 -22 -21 -21 M-66 -2 Q-32 -19 6 -20 M9 22 Q45 20 64 12 M44 16 l24 -8" fill="none" stroke="#ebe5bd" stroke-width="2.6" />
{/snippet}
{#snippet crust(baked:number)}
  <ellipse rx="92" ry="30.5" fill={custard} stroke="#bb935b" stroke-width="1" />
  {#each pasta as s (s.i)}
    <g transform="translate({81*s.x} {22*s.y}) rotate({s.angle}) scale(.89)">{@render elbow(1,1,1)}</g>
  {/each}
  {#if baked>0}
    <g opacity={baked}>
      <ellipse rx="91.8" ry="30.5" fill="#d5a257" stroke="#ad783c" stroke-width="1.7" />
      {#each toasted as s (s.i)}
        <path transform="translate({80*s.x} {22*s.y}) rotate({s.angle*.22}) scale({.73+s.i%4*.11})" d="M-10 -.4 q2 -3 8 -4 q6 -.5 10 2 q3 2 -1 4 q-4 2 -9 1 q-6 0 -8 -3Z" fill={s.i%3?'#bd8342':'#ebb968'} stroke="none" />
      {/each}
      {#each pasta as s (s.i)}
        {#if s.i%3!==1}<g transform="translate({81*s.x} {22*s.y}) rotate({s.angle}) scale(.83)" fill="none">
          <path d="M-8 2 Q-9 -5 -3 -7.3 Q4 -10 8 -2" stroke="#b37936" stroke-width="5.1" />
          <path d="M-8 1.1 Q-8 -4.4 -3.2 -6.5 Q2.5 -9 6.7 -3.4" stroke="#f1c57b" stroke-width="3.5" />
          <ellipse cx="-8" cy="1.8" rx="2.6" ry="1.4" fill="#946931" stroke="#e3ae61" stroke-width="1" />
        </g>{/if}
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet spoonIntoDish()}
  {@const drawn=(current+ease(f,.19,.33))/4}
  <g transform="translate({px} {py}) scale({ps})">
    {@render pot(shadow)}
    {#if drawn<1}<ellipse cx={drawn*26} rx={58*(1-drawn*.82)} ry={13.6*(1-drawn*.69)} fill={custard} stroke="none" />{/if}
  </g>
  <g transform="translate({dx} {dy}) scale({ds})">
    {@render dish()}
    <clipPath id="{id}-well"><ellipse rx="92" ry="30.5" /></clipPath>
    <g clip-path="url(#{id}-well)">
      {#each loads as _,j (j)}
        {@const deposited=ease(assembly-j,.66,.92)}
        {#if deposited>0}<ellipse cx={centers[j]*74} rx={46*Math.sqrt(deposited)} ry={33*Math.sqrt(deposited)} fill={custard} stroke="none" />{/if}
      {/each}
    </g>
  </g>
  <!-- Food starts in the pot, gathers on the spoon at contact, then slides into the dish. -->
  {#each loads as group,j (j)}
    {#each group as s (s.i)}
      {#if assembly<=j+.19}<g transform="translate({px+ps*50*s.x} {py+ps*(10*s.y-1.9*(1-s.x*s.x))}) rotate({s.angle}) scale({ps*.69})">{@render elbow(1,1,1)}</g>{/if}
    {/each}
  {/each}
  <g transform="translate({sx} {sy}) rotate({-20+22*ease(f,.62,.75)-22*retreat})">{@render spoon()}</g>
  {#each loads as group,j (j)}
    {#each group as s,k (s.i)}
      {@const u=assembly-j}
      {#if u>.19}
        {@const gather=ease(u,.19,.28)}
        {@const fall=part(u,.64+.005*k,.77+.005*k)}
        {@const fromX=px+ps*50*s.x}
        {@const fromY=py+ps*(10*s.y-1.9*(1-s.x*s.x))}
        {@const toX=dx+ds*81*s.x}
        {@const toY=dy+ds*22*s.y}
        {@const loadX=sx+(s.x-centers[j])*17+(k%4-1.5)*3.2}
        {@const loadY=sy-3+s.y*3.1-(k%2)*2.1}
        <g transform="translate({mix(mix(fromX,loadX,gather),toX,fall)} {mix(mix(fromY,loadY,gather),toY,fall*fall)}) rotate({s.angle+16*gather*(1-fall)}) scale({mix(ps*.69,ds*.89,fall)})">{@render elbow(1,1,1)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet dotSurface(t:number,baked=0)}
  {@const move=part(t,.13,.78)}
  {@const leave=ease(t,.83,.98)}
  {@const x=mix(-64,67,move)}
  {@const y=-48-27*leave}
  {#if t<.98}<g transform="translate({x+8*leave} {y}) rotate({17+7*Math.sin(t*35)}) scale(.77)" opacity={1-leave}>{@render spoon()}</g>{/if}
  {#each dots as [tx,ty],i (tx)}
    {@const at=.13+.65*(tx+64)/131}
    {@const drop=part(t,at,at+.135)}
    {@const slide=ease(t,at-.075,at)}
    {@const ox=(i%3-1)*5*(1-slide)}
    {@const oy=(-3-Math.floor(i/3)*3)*(1-slide)}
    {#if baked<1}
      <g transform="translate({mix(x+ox,tx,drop)} {mix(y+oy,ty,drop*drop)}) rotate({i*7-13}) scale({1-baked})" stroke-width="1">
        <path d="M-8 -2 1 -5 8 -2 7.5 2 0 5 -8 2Z" fill="#eaba4a" stroke="#996924" />
        <path d="M-8 -2 0 -5.5 8 -2 0 1.5Z" fill="#fff5a8" stroke="#b48b37" />
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet sprinkle(t:number,isCheese:boolean,baked=0)}
  {@const bits=isCheese?cheeseSites:topping}
  {@const travel=part(t,.13,.74)}
  {@const leave=ease(t,.80,1)}
  {@const lip=-77+154*travel+11*leave}
  {@const height=-57-14*leave}
  {@const tilt=-39*ease(t,.035,.16)}
  {@const rad=tilt*Math.PI/180}
  {@const size=isCheese?.40:.45}
  {#if t<1}<g transform="translate({lip} {height}) rotate({tilt}) scale({size}) translate(71 0)" opacity={1-leave}>{@render bowl()}</g>{/if}
  {#each bits as s (s.i)}
    {@const at=.13+.61*(s.x+1)/2}
    {@const slide=ease(t,at-.115,at)}
    {@const fall=part(t,at,at+.17)}
    {@const ox=(71+s.x*44)*size*(1-slide)}
    {@const oy=(s.y*9-1.5)*size*(1-slide)}
    {@const x=mix(lip+ox*Math.cos(rad)-oy*Math.sin(rad),81*s.x,fall)}
    {@const y=mix(height+ox*Math.sin(rad)+oy*Math.cos(rad),23.8*s.y-2,fall*fall)}
    <g transform="translate({x} {y}) rotate({s.angle+tilt*(1-fall)}) scale({mix(isCheese?.66:.77,1,fall)})" opacity={isCheese?1-baked:1-.28*baked}>
      {#if isCheese}
        <g transform="rotate(-16) scale(1.3 1)">{@render cheddar(s.i)}</g>
        <g transform="translate(2 2.7) rotate(25)">{@render cheddar(s.i+1)}</g>
      {:else}{@render crumb(s.i)}{/if}
    </g>
  {/each}
{/snippet}

{#if step===11}{@render spoonIntoDish()}
{:else if step===12 || step===13}
  <g transform="translate(160 126) scale(1.12 1)">
    {@render dish()}{@render crust(0)}{@render dotSurface(step===12?p:1)}
    {#if step===13}
      {@render sprinkle(part(p,0,.49),true)}
      {#if p>=.47}<g opacity={ease(p,.47,.52)}>{@render sprinkle(part(p,.49,.995),false)}</g>{/if}
    {/if}
  </g>
{:else if step===14}
  {@const insert=ease(p,.025,.24)}
  {@const close=ease(p,.25,.37)}
  {@const open=ease(p,.72,.83)}
  {@const pull=ease(p,.835,.985)}
  {@const front=1-insert+pull}
  {@const baked=ease(p,.38,.72)}
  <KitchenOven heat={1} setting="180°C" timing="30–45 min" door={1-close+open}>
    <g transform="translate(160 {mix(97,125,front)}) scale({mix(.62,1.12,front)} {mix(.55,1,front)})">
      {@render dish()}{@render crust(baked)}{@render dotSurface(1,baked)}{@render sprinkle(1,true,baked)}{@render sprinkle(1,false,baked)}
      {#if open>0}<g transform="translate(4 -27)">{@render steam(p,.75*open)}</g>{/if}
    </g>
  </KitchenOven>
{/if}
