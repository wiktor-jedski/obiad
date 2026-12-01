<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { lid, pot, stream } from './OssobucoFood.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { kettle, water } from './BeefStewFood.svelte';
  import { bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { meat, tagine, flipTime, swirlTime, hotPad } from './LambTagineFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const crumbs=Array.from({length:25},(_,i)=>({i,col:i%5,row:Math.floor(i/5),order:(i*17%25)/24}));
  const frame=$derived(step===19?ease(p,.02,.28):0);
  const off=$derived(step===19?ease(p,.28,.59):0);
  const heat=$derived(step===9?.72*ease(p,0,.15):step<=14?.72:step===15?.72+.28*ease(p,.45,.84):step===16?1-.69*ease(p,.03,.24):.31*(1-off));
  const closed=$derived(step===16?ease(p,.19,.47):step===17?1-ease(p,.025,.30):0);
  const boil=$derived(step===15?.15+.85*ease(p,.44,.91):step===16?1-.73*ease(p,.04,.30):step>=17?.27*(1-off):step===14?.13*ease(p,.30,.87):0);
</script>

{#snippet turnLamb()}
  {@const t=flipTime(p)}
  {@const i=Math.min(meat.length-1,Math.floor(t))}
  {@const f=t-i}
  {@const next=meat[Math.min(i+1,meat.length-1)]}
  {@const close=ease(f,.04,.24)-ease(f,.72,.83)}
  {@const move=ease(f,.80,1)}
  {@const lift=10*Math.sin(Math.PI*part(f,.23,.73))}
  <g transform="translate({160+mix(meat[i][0],next[0],move)} {93+mix(meat[i][1],next[1],move)-lift-12*(1-close)}) rotate({-14+24*Math.sin(Math.PI*part(f,.23,.73))}) scale(.79)" opacity={ease(p,.37,.407)-ease(p,.94,.985)}>{@render tongs(1-close)}</g>
{/snippet}

{#snippet crumble(t:number,dissolve:number)}
  {@const press=ease(t,.06,.21)-ease(t,.29,.39)+ease(t,.39,.50)-ease(t,.56,.68)}
  {@const tip=ease(t,.52,.67)}
  {@const away=ease(t,.83,.97)}
  {@const tx=151}
  {@const ty=53}
  <defs><g id="{id}-cube" transform="scale(1.95)">{@render stockCube()}</g></defs>
  {#if away<1}<g transform="translate({tx-55*away} {ty+13-16*away}) rotate({23*tip}) scale(-1 .82)" opacity={1-away}>{@render spoon()}</g>{/if}
  {#each crumbs as c (c.i)}
    {@const dx=-15+c.col*6}
    {@const dy=-15+c.row*6}
    {@const free=ease(t,c.col<3?.20:.50,c.col<3?.29:.60)}
    {@const fall=part(t,.55+.21*c.order,.68+.23*c.order)}
    {@const x=dx+3}
    {@const y=dy+3}
    {@const endX=160+(c.col-2)*17+8*Math.sin(c.i)}
    {@const endY=94+(c.row-2)*5+3*Math.cos(c.i)}
    <clipPath id="{id}-grain{c.i}"><rect x={dx} y={dy} width="6" height="6"/></clipPath>
    <g transform="translate({mix(tx+x+(c.col-2)*2.1*free,endX,fall)} {mix(ty+y+free*(7-.58*y),endY,fall*fall)}) rotate({(c.i%2?1:-1)*fall*(58+c.i*7)}) scale({1-.23*fall}) translate({-x} {-y})" opacity={1-dissolve}><g clip-path="url(#{id}-grain{c.i})"><use href="#{id}-cube"/></g></g>
  {/each}
  {#if t<.69}
    <g transform="translate({tx-5+11*ease(t,.36,.41)+21*ease(t,.59,.69)} {ty-33+22*press-20*ease(t,.59,.69)}) rotate(-8) scale(.89 -.56) rotate(107)" opacity={1-ease(t,.59,.69)}>{@render spoon()}</g>
  {/if}
{/snippet}

{#snippet pourWater()}
  {@const tilt=ease(p,.06,.22)-ease(p,.80,.94)}
  {@const gone=ease(p,.83,.995)}
  {@const lipX=185+21*(1-tilt)+79*gone}
  {@const lipY=49-10*(1-tilt)-38*gone}
  {@const flow=ease(p,.205,.28)-ease(p,.75,.81)}
  {@render stream(lipX,lipY,173,93,water,6,flow)}
  {#if gone<1}<g transform="translate({lipX} {lipY}) rotate({-43*tilt}) scale(.66) translate(66 42)" opacity={1-gone}>{@render kettle(.84*(1-ease(p,.22,.78)),1,p,id+'-glass',tilt)}</g>{/if}
{/snippet}

<g transform="translate({160-78*frame} {93+13*frame}) scale({1-.29*frame}) translate(-160 -93)">
  {@render burner(160,179,heat)}
  {#if frame>0}<g transform="translate(366 175)" opacity={frame}>{@render hotPad()}</g>{/if}
  <g transform="translate({206*off} {-14*Math.sin(Math.PI*off)})">
    {@render pot('#89735c')}
    <g transform="translate(160 93)">
      {@render tagine(step,p)}
      {#if boil>0}{@render bubbling(p,boil)}{/if}
      {#if step>=10 || p>.5}
        <g opacity={1-closed}>{@render vapour(p,step<14?.3:step===19?.56-.37*ease(p,.53,.98):.34+.5*boil)}</g>
      {/if}
    </g>
  </g>
</g>

{#if step===9}
  <g transform="translate(0 -27)">{@render oilBottle(1.15*p)}</g>
  {#if p>.52}<g opacity={ease(p,.52,.61)}>{@render clock(59,50,'3–4 min',ease(p,.56,.96))}</g>{/if}
{:else if step===10}{@render turnLamb()}
{:else if step===12}{@render spoonPour(part(p,0,.29),137,93,'#e1a237',true)}
{:else if step===13}{@render crumble(p,0)}
{:else if step===14}{@render crumble(1,ease(p,.24,.64))}{@render pourWater()}
{:else if step===16 || step===17}
  {#if closed>0}
    <g transform="translate({160+64*(1-closed)} {90-96*(1-closed)}) rotate({-15*(1-closed)})" opacity={Math.min(1,closed*6)}>{@render lid()}</g>
    {#if closed>.7}<g transform="translate(82 85) scale(.46)" opacity={closed}>{@render vapour(p,.42)}</g>{/if}
  {/if}
  <g opacity={step===16?ease(p,.44,.56):ease(p,.30,.40)}>{@render clock(62,45,step===16?'1 h':'30 min',ease(p,step===16?.49:.32,.96))}</g>
{:else if step===18}
  {@const inspect=ease(p,.78,.85)-ease(p,.91,.98)}
  {#if p>.52}<g transform="translate(55 47) scale(1.18 1)" opacity={ease(p,.52,.65)}>{@render clock(0,0,'20–30′',ease(p,.55,.88))}</g>{/if}
  {#if inspect>0}<g transform="translate({124+15*(1-inspect)} {98-24*(1-inspect)}) scale(.65)" opacity={inspect}>{@render fork()}</g>{/if}
  <g transform="translate(23 -32)">{@render thermometer(p,'63°C')}</g>
{:else if step===19}
  {#if p>.53}<g opacity={ease(p,.53,.64)}>{@render clock(219,61,'3 min',ease(p,.58,.97))}</g>{/if}
{/if}
{#if step===9 || step===11 || step===12 || step===15 || step===18}
  {@const t=swirlTime(step,p)}
  {@const touch=ease(t,0,.085)-ease(t,.92,1)}
  {@const theta=t*Math.PI*4}
  {#if touch>0}<g opacity={touch}><WoodenSpoon x={160+58*Math.sin(theta)} y={93+10*Math.cos(theta)-28*(1-touch)} angle={30-17*Math.sin(theta)}/></g>{/if}
{/if}
