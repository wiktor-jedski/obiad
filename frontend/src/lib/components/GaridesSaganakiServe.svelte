<svelte:options namespace="svg" />
<script lang="ts">
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { counterBase } from './CarbonaraFood.svelte';
  import { crustyBread } from './CarbonadaCriollaFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { penne, tubes, feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bowl, ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { anatomy, body, cheese, cubes, fish, red, sauce, vegetable, vegetables } from './GaridesSaganakiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const pasta=$derived(step===14);
  const load=$derived(part(p,.015,.29));
  const fold=$derived(2*part(p,.31,.59));
  const k=$derived(Math.min(1,Math.floor(fold)));
  const f=$derived(fold-k);
  const pickX=$derived(k===0?-14:15);
  const lift=$derived(Math.sin(Math.PI*ease(f,.17,.72)));
  const swing=$derived((k===0?11:-11)*lift);
  const aim=$derived(pasta?ease(p,.60,.735):ease(p,.025,.225));
  const serve=$derived(pasta?part(p,.73,.943):part(p,.222,.685));
  const present=$derived(pasta?ease(p,.94,.995):ease(p,.70,.965));
  const out=$derived(ease(serve,.81,1));
  const c=$derived({x:mix(239.3,154,aim),y:mix(110,80,aim),r:60,s:mix(.932,.79,aim)});
  const bx=$derived(mix(187,pasta?160:120,present));
  const by=$derived(mix(133,pasta?121:110,present));
  const bs=$derived(mix(.94,pasta?1.39:1.28,present));
  const level=$derived(ease(serve,.17,.80));
  function pose(x:number,y:number,i:number,a:number,size:number){
    const pos=transfer(serve,c,x,y,bx+x*bs,by+y*bs,i);
    return `translate(${pos.x} ${pos.y}) rotate(${a+pos.turn}) scale(${size*mix(c.s,bs,pos.fall)})`;
  }
  const sourcePose=$derived(tipped(serve,c));
  const crumb='M-3 12 Q-3 -1 8 -9 Q15 -15 22 -11 Q34 -6 34 3 Q34 11 24 14 Q9 20 -3 15Z';
</script>

{@render anatomy(id)}
{#if aim<1}<g opacity={1-aim}>{@render counterBase(1,0)}</g>{/if}
{#if aim>0}
  <g transform="translate({bx} {by+22*(1-aim)}) scale({bs})" opacity={aim}>
    {#if pasta}{@render plate()}{:else}{@render bowl()}{/if}
    {#if level>0}<g transform="translate({-21*(1-level)} 0) scale({pasta?1.08:1.04} {pasta?1.08:.96})">{@render sauce(1,pasta?1:0,level)}</g>{/if}
  </g>
{/if}
{#if serve<1}
  <g transform="translate({-20*out} {-2*out}) {sourcePose}" opacity={1-out}>
    {@render saucepan(id,0,'#837367')}
    {#if level<1}<g transform="translate({55*level} 0)">{@render sauce(1,pasta?1:0,(1-level)**2)}</g>{/if}
    {#if pasta && load<1}<g transform={tipPose(load,-12,-45,35,61)} opacity={1-ease(load,.81,1)}>{@render sieve()}</g>{/if}
    {#if serve===0}<g opacity=".42">{@render steam(1,-16,p)}</g>{/if}
  </g>
  {@render stream(c.x,c.y,bx-20*(1-level),by,red(1,pasta?1:0),pasta?5.8:7.8,ease(serve,.12,.20)-ease(serve,.74,.85))}
{/if}
{#each vegetables as s (s.i)}
  <g transform={pose(s.x*(pasta?50:48),s.y*(pasta?12:10)+1,s.i,s.angle,1)}>{@render vegetable(s.kind,s.i)}</g>
{/each}
{#if pasta}
  {#each tubes as s (s.i)}
    {@const x=(46+13*present)*s.x}
    {@const y=(10.4+1.4*present)*s.y}
    {@const caught=Math.abs(x-pickX)<14 && Math.abs(y-1)<6}
    {@const a=s.angle+(caught?lift*27:0)}
    {@const size=.65+.13*present}
    {@const coat=ease(fold,(s.x<0?0:1)+.17,(s.x<0?0:1)+.74)}
    <g transform={load<1?`${sourcePose} ${feedPose(load,-12,-45,35,s.x,s.y,s.i/27,x,y)} rotate(${a}) scale(${size})` : pose(x+(caught?swing:0),y-(caught?lift*18:0),s.i,a,size)}>
      {@render penne(1)}
      {#if coat>0}<path d="M-12 2q2 -5 7 -5l12 -.8q-2 2 -6 2.4l-7 .8q-2 3 -6 2.6Z" fill="#ce7144" opacity={.88*coat} stroke="none"/>{/if}
    </g>
  {/each}
{/if}
{#each fish as [x,y,a],i (x)}
  <g transform="{pose(x,y,i,a,.405)} translate(18 -2)">{@render body(id)}</g>
{/each}
{#each cubes as [x,y,a],i (x)}
  <g transform={pose(x,y,i,a,.84)}>{@render cheese(1)}</g>
{/each}
{#if pasta && p>=.285 && p<.615}
  {@const reach=ease(p,.285,.32)-ease(p,.58,.615)}
  {@const x=mix(pickX,15,ease(f,.78,1))+swing}
  <g transform="{sourcePose} translate({x} {1-18*lift-22*(1-reach)}) scale(.69)" opacity={reach}>{@render tongs(1-(ease(f,.04,.16)-ease(f,.70,.80)))}</g>
{/if}
{#if level>0}<g opacity={.64*level}>{@render steam(bx,by-17*bs,p)}</g>{/if}
{#if !pasta && present>0}
  <defs><clipPath id="{id}-bread-face"><path d={crumb}/></clipPath></defs>
  <g transform="translate({320-77*present} {150-3*present})" opacity={present}>
    <g transform="scale(.72 .86)">{@render plate()}</g>
    {#each [[-25,-4,-27],[-2,-3,-14],[19,-1,-5]] as [x,y,a] (x)}
      <g transform="translate({x} {y}) rotate({a}) scale(.94) translate(-14 -3)">
        <path d="M-8 9Q-9 -5 4 -14Q12 -21 19 -15Q34 -9 35 0L32 7 11 13 -4 16Z" fill="#bd8548" stroke="#936336" stroke-width="1.7"/>
        <g clip-path="url(#{id}-bread-face)">{@render crustyBread()}</g><path d={crumb} fill="none" stroke="#bb874f" stroke-width="2.4"/>
      </g>
    {/each}
  </g>
{/if}
