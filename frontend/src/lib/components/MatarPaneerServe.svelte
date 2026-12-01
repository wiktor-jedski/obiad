<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Skillet from './Skillet.svelte';
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate,steam } from './PierogiFood.svelte';
  import { naan,seasoning } from './ChickenHandiFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { pea } from './ChickenGratinFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { fond } from './CurryRiceWithChickenFood.svelte';
  import { bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { cube,cubes,peas,sauce,sauceColor,garnishedPortion } from './MatarPaneerFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bowls=[85,235], herbs=sites(18);
  const aside=$derived(step===16?ease(p,.012,.17):1);
  const panSize=$derived(mix(1,.54,aside));
  const sx=$derived(mix(146,155,aside));
  const sy=$derived(mix(120,63,aside)-132*(step===16?ease(p,.91,.995):1));
  const by=$derived(mix(247,133,aside));
  const time=$derived(step===16?4*part(p,.17,.91):4);
  const k=$derived(Math.min(3,Math.floor(time)));
  const f=$derived(time-k);
  const pick=ease;
  const removed=$derived((k+pick(f,.14,.28))/4);
  const morsels=[...peas.map(a=>{
    const srcX=76*a.x, batch=Math.min(3,Math.max(0,Math.floor((srcX+70)/35)));
    const destX=31*a.y, bowlX=(batch<2?-19:19)+destX;
    const depth=Math.max(-1,Math.min(1,(srcX+52.5-35*batch)/18));
    return {key:`pea${a.i}`,cheese:false,srcX,srcY:15*a.y,batch,scoopX:7.9*a.y,scoopY:a.x*1.6,
      destX,destY:10*depth*Math.sqrt(1-(bowlX/55)**2),angle:a.angle};
  }),...cubes.map((a,i)=>({key:`cube${i}`,cheese:true,srcX:a[0],srcY:a[1],batch:i%4,scoopX:i<4?-5.6:6.1,scoopY:-1.8,
    destX:i<4?-7:7,destY:i<4?-6:2.5,angle:(i%3-1)*7}))];
  function pose(b:number,t:number){
    const src=sx+panSize*cubes[b][0], target=bowls[b%2]+(b<2?-19:19);
    const high=1-ease(t,0,.14),carry=ease(t,.28,.59),back=ease(t,.83,1);
    const tilt=41*(ease(t,.59,.70)-ease(t,.77,.83));
    const x=mix(mix(src,target-9,carry),sx+panSize*cubes[Math.min(b+1,3)][0],back);
    const y=mix(mix(sy-22*high,by-26,carry)-23*Math.sin(carry*Math.PI),sy-22,back)-20*Math.sin(back*Math.PI);
    return {x,y,target,tilt};
  }
  const ladle=$derived(pose(k,f));
</script>

{#snippet dishes()}
  {#each bowls as x,j (x)}
    {@const first=ease(time,j+.64,j+.81)}
    {@const second=ease(time,j+2+.64,j+2+.81)}
    <g transform="translate({x} {by}) scale(.94)">
      {@render bowl()}
      {#if first>0}<g transform="translate({-17*(1-second)} .4) scale(.72 .68)">{@render sauce(.46*first+.54*second)}</g>{/if}
    </g>
  {/each}
{/snippet}

{#snippet solids()}
  {#each morsels as bit,i (bit.key)}
    {@const b=bit.batch}
    {@const t=part(time-b)}
    {@const h=pose(b,t)}
    {@const gather=ease(t,.14,.28)}
    {@const at=.635+.009*(i%6)}
    {@const drop=part(t,at,at+.135)}
    {@const rad=h.tilt*Math.PI/180}
    {@const u=bit.scoopX}
    {@const v=bit.scoopY}
    {@const targetX=h.target+bit.destX}
    {@const targetY=by+bit.destY-.6}
    {@const x=mix(mix(sx+panSize*bit.srcX,h.x+u*Math.cos(rad)-v*Math.sin(rad),gather),targetX,drop)}
    {@const y=mix(mix(sy+panSize*bit.srcY,h.y+u*Math.sin(rad)+v*Math.cos(rad),gather),targetY,drop*drop)}
    <g transform="translate({x} {y}) rotate({bit.angle+h.tilt*(1-drop)}) scale({mix(mix(panSize*(bit.cheese?1.01:.93),bit.cheese?.48:.45,gather),bit.cheese?.82:.81,drop)})">
      {#if bit.cheese}{@render cube(1,Math.PI,.64)}{:else}{@render pea()}{/if}
    </g>
  {/each}
{/snippet}

{#snippet garnish()}
  {@const t=2*part(p,.035,.83)}
  {@const b=Math.min(1,Math.floor(t))}
  {@const beat=t-b}
  {@const move=ease(t,.79,1.10)}
  {@const lx=mix(bowls[0],bowls[1],move)}
  {@const ly=by-67-11*Math.sin(Math.PI*move)}
  {@const tip=43*(ease(beat,.08,.28)-ease(beat,.73,.92))}
  {@const rad=tip*Math.PI/180}
  {@const gone=ease(p,.75,.86)}
  {#if gone<1}<g transform="translate({lx+26*gone} {ly-48*gone}) rotate({tip}) scale(.43 .46) translate(-67 0)" opacity={1-gone}>{@render bowl()}</g>{/if}
  {#each herbs as a (a.i)}
    {@const j=a.i%2}
    {@const at=j+.24+Math.floor(a.i/2)*.041}
    {@const slide=1-ease(t,at-.14,at)}
    {@const fall=part(t,at,at+.19)}
    {@const u=(-27+18*a.x)*slide}
    {@const v=(-1+4*a.y)*slide}
    {@const x=mix(lx+u*Math.cos(rad)-v*Math.sin(rad),bowls[j]+48*a.x,fall)}
    {@const y=mix(ly+u*Math.sin(rad)+v*Math.cos(rad),by-1+9*a.y,fall*fall)}
    <g transform="translate({x} {y}) rotate({a.angle+53*fall}) scale({mix(.62,.85,fall)})">{@render chopped()}</g>
  {/each}
{/snippet}

{#if step===16 || step===17}
  {#if step===16}
    <g transform="translate({sx} {sy}) scale({panSize}) translate(-146 -120)">
      {@render burner(146,169,.34*(1-aside))}<Skillet/>{@render oil(.49,0,p)}<g opacity=".66">{@render fond()}</g>
      <g transform="translate({146+50*removed} 120)">{@render sauce(1-removed)}</g>
      {#if removed<1}<g opacity={1-removed}>{@render seasoning('garam',1,146,119,0,0,true)}</g>{/if}
    </g>
  {:else}
    {@const bread=ease(p,.69,.97)}
    <g transform="translate(159 {mix(-44,68,bread)}) scale(.92)">
      {@render plate()}<g transform="translate(-5 -1) rotate(-8) scale(.88 .78)">{@render naan()}</g>
      <g transform="translate(7 -5) rotate(6) scale(.82 .77)">{@render naan()}</g>
    </g>
  {/if}
  {@render dishes()}
  {#if step===16 && p>=.15 && time<4}
    {@const full=pick(f,.14,.27)*(1-ease(f,.63,.79))}
    {@const rad=ladle.tilt*Math.PI/180}
    {@const flow=ease(f,.625,.66)-ease(f,.76,.80)}
    {#if flow>0}<path d="M{ladle.x+11*Math.cos(rad)} {ladle.y+11*Math.sin(rad)}Q{ladle.target} {ladle.y+15} {ladle.target} {mix(ladle.y+11*Math.sin(rad),by,ease(f,.625,.657))}" stroke={sauceColor} stroke-width={5.5*flow} fill="none"/>{/if}
    <g transform="translate({ladle.x} {ladle.y}) rotate({ladle.tilt}) scale(.92) translate(11 1)" opacity={ease(p,.15,.18)-ease(p,.894,.912)}><KitchenLadle {full} liquid={sauceColor}/></g>
  {/if}
  {@render solids()}
  {#if step===17}{@render garnish()}{/if}
  {#each bowls as x,j (x)}{#if time>j+.78}<g transform="translate({x} {by-16}) scale(.74)">{@render steam(p+j*.31,.58*ease(time,j+.78,j+.96))}</g>{/if}{/each}
{:else if step===18}
  <clipPath id="{id}-fridge"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge)"><Leftovers step={6} progress={p}>
    {#snippet leftovers()}{@render garnishedPortion()}{/snippet}
  </Leftovers></g>
{/if}
