<svelte:options namespace="svg" />

<script lang="ts">
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { almond, bites, cream, dishes, morsel, plateY } from './TortelliniWithBroccoliFood.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const id=$props.id();
  const flakes=sites(22).map(s=>({...s, dish:s.i%2, order:Math.floor(s.i/2)/10}));
  const serving=$derived(step===15);
  const left=$derived(part(p,.045,.477));
  const right=$derived(part(p,.515,.953));
  const lx=$derived(mix(mix(serving?203:86,serving?111:84,ease(p,0,.13)),235,ease(p,.458,.58)));
  const ly=$derived(serving?71:69);
  const tipping=(t:number)=>ease(t,.045,.22)-ease(t,.84,1);
  const angle=$derived((serving?34:27)*(tipping(left)+tipping(right)));
  const rim=$derived(serving?48.36:27);
  const remain=$derived(1-(ease(left,.22,.79)+ease(right,.22,.79))*.5);
  const leave=$derived(ease(p,.943,1));

  // Every piece starts on the moving vessel, slides to its lip, and only then falls onto its plate.
  function pose(t:number,order:number,x:number,y:number,tx:number,ty:number) {
    const at=.25+order*.35, slide=ease(t,at-.14,at), fall=part(t,at,at+.19);
    const r=angle*Math.PI/180, dx=(x-rim)*(1-slide), dy=y*(1-slide);
    return `translate(${mix(lx+dx*Math.cos(r)-dy*Math.sin(r),tx,fall)} ${mix(ly+dx*Math.sin(r)+dy*Math.cos(r),ty,fall*fall)})`;
  }
</script>

{#each dishes as cx,dish (cx)}
  {@const t=dish?right:left}
  {@const coat=serving?ease(t,.23,.81):1}
  <g transform="translate({cx} {plateY(dish)})">
    {@render plate()}
    <clipPath id="{id}-dish-{dish}"><ellipse rx="56.5" ry="14.7" /></clipPath>
    {#if coat>0}<g clip-path="url(#{id}-dish-{dish})">
      <g transform="translate({(dish?5:29)*(1-coat)} 0) scale({Math.sqrt(coat)})">
        <path d="M-54 0 Q-50 -9 -27 -10 Q-6 -15 12 -11 Q35 -14 48 -5 Q60 -4 54 3 Q46 11 22 11 Q-2 17 -19 11 Q-44 13 -53 6Z" fill={cream} stroke="#d5c6a7" stroke-width="1.05" />
        <path d="M-44 2 Q-32 -4 -21 -3 M26 6 L35 4" fill="none" stroke="#fff8e4" stroke-width="1.4" />
      </g>
    </g>{/if}
  </g>
{/each}
{#if serving}
  {#if leave<1}<g opacity={1-leave} transform="translate({lx+65*leave} {ly-57*leave}) rotate({angle}) translate({-rim} 0) scale(.60)">
    {@render pan(0,0,'#84796a')}
    {#if remain>0}<ellipse cx={24*(1-remain)} rx={80*Math.sqrt(remain)} ry={18*Math.sqrt(remain)} fill={cream} stroke="#beac87" stroke-width="1.2" />{/if}
  </g>{/if}
  {#each dishes as cx,dish (cx)}
    {@const t=dish?right:left}
    {@render stream(`M${lx} ${ly} Q${lx+5} ${ly+6} ${cx+(dish?5:29)} ${plateY(dish)}`,.205,.797,t,cream,3.8)}
  {/each}
{/if}
{#each bites as b (b.i)}
  {@const t=b.dish?right:left}
  {@const fall=serving?part(t,.25+b.j/9*.35,.44+b.j/9*.35):1}
  {@const destX=dishes[b.dish]+b.x}
  {@const destY=plateY(b.dish)+b.y}
  <g transform="{serving?pose(t,b.j/9,b.sx*65*.60,b.sy*13*.60,destX,destY):`translate(${destX} ${destY})`} rotate({mix(b.angle*.62,b.angle,fall)}) scale({mix(.51,.91,fall)})">
    {@render morsel(b.kind,1,1)}
  </g>
{/each}
{#if !serving}
  {#if leave<1}<g opacity={1-leave} transform="translate({lx+37*leave} {ly-29*leave}) rotate({angle}) translate({-rim} 0) scale({rim/71})">{@render bowl()}</g>{/if}
  {#each flakes as s (s.i)}
    {@const t=s.dish?right:left}
    {@const fall=part(t,.25+s.order*.35,.44+s.order*.35)}
    {@const flutter=Math.sin(fall*Math.PI*2+s.i)*Math.sin(fall*Math.PI)}
    <g transform="{pose(t,s.order,s.x*21,s.y*5,dishes[s.dish]+s.x*46,plateY(s.dish)+s.y*9-5)} translate({3*flutter} 0) rotate({s.angle+51*flutter}) scale({mix(.53,.73,fall)} {mix(.48,.71,fall)*(1-.45*Math.abs(flutter))})">
      {@render almond()}
    </g>
  {/each}
{/if}
