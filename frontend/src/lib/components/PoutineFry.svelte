<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './RisottoPot.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { fry, drainPlate, batch, sticks, panSites, drainSite } from './PoutineFood.svelte';
  let {step,progress:p}: {step:number;progress:number} = $props();
  const oil='#d9b560';
  const id=$props.id();
  const panX=79, panY=122;
  const pack=$derived(step===5 ? ease(p,.81,.98) : 0);
  function batchTime(b:number) {return step===5?1:part(p,b===0?.025:.51,b===0?.51:.98)}
  function removal(b:number) {return b===0?part(batchTime(0),.64,.995):step===5?part(p,.03,.81):0}
  function movement(b:number) {
    const t=batchTime(b), out=removal(b);
    const take=ease(t,.11,.34), collect=ease(t,.025,.11), spread=ease(t,.32,.41);
    const scoop=ease(out,0,.23), carry=ease(out,.23,.78), land=ease(out,.76,.93);
    const rawX=238+(b-.5)*38, rawY=60+b*4;
    const targetX=228+(b-.5)*39, targetY=145-5*b;
    return {t,out,take,collect,spread,scoop,carry,land,rawX,rawY,targetX,targetY,
      x:mix(mix(rawX,panX,take),targetX,carry),
      y:mix(mix(rawY,panY,take)-23*Math.sin(Math.PI*take),targetY,carry)-39*Math.sin(Math.PI*carry),
      cooked:ease(t,.4,b===0?.62:.87)};
  }
  function stickPose(b:number,i:number,m:ReturnType<typeof movement>) {
    const [dx,dy,a]=panSites[i], d=drainSite(b,i);
    const cluster=dx*.21, huddle=dy*.43;
    const startX=mix(dx*.51,cluster,m.collect), startY=mix(dy*.51,huddle,m.collect);
    const offsetX=mix(mix(mix(startX,dx,m.spread),cluster,m.scoop),d.x-m.targetX,m.land);
    const offsetY=mix(mix(mix(startY,dy*.66,m.spread),huddle,m.scoop),d.y-m.targetY,m.land);
    return `translate(${m.x+offsetX-73*pack} ${m.y+offsetY-14*pack}) rotate(${mix(mix(mix(-14+i*2.7,a,m.spread),-8+i*2,m.scoop),d.a,m.land)}) scale(.69)`;
  }
</script>

{#snippet pan(level:number,hot:number)}
  <g transform="translate(146 170) scale(1.13 .8)">{@render burner(hot>0)}</g>
  <g transform="translate(0 -14)"><Skillet metalHandle/></g>
  <path d="M43 106 A103 38 0 0 0 249 106 L243 140 Q240 154 216 160 Q146 183 75 160 Q52 154 49 139Z" fill="#667579" stroke="#37372d" stroke-width="2"/>
  <path d="M60 145 q17 18 73 21" fill="none" stroke="#a6b7b3" stroke-width="2.8"/>
  <defs><clipPath id="{id}-inside"><ellipse cx="146" cy="106" rx="96" ry="31.5"/></clipPath></defs>
  <g clip-path="url(#{id}-inside)">
    <ellipse cx="146" cy="136" rx="93" ry="31" fill="#414f50"/>
    {#if level>0}
      {@const r=Math.sqrt(level)}
      <ellipse cx={mix(155,146,r)} cy={mix(125,121,r)} rx={94*r} ry={31*r} fill={oil} stroke="#bb974c" stroke-width="1.2"/>
      <path d="M74 120 q11 6 24 6 m54 6 q23 -1 39 -8 M155 99 q16 -.4 28 3" fill="none" stroke="#f6df92" opacity={hot} stroke-width="1.85"/>
    {/if}
  </g>
{/snippet}

<g stroke="#423a2e" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step===2}
    {@const tip=ease(p,.02,.135)-ease(p,.42,.52)}
    {@const fill=ease(p,.135,.42)}
    {@const heat=ease(p,.44,.95)}
    {@const leave=ease(p,.48,.61)}
    {@render pan(fill,heat)}
    {#if leave<1}
      {@const lx=151+116*leave}
      {@const ly=57-47*leave}
      {@render stream(lx,ly,155,120,oil,5.1,ease(p,.12,.152)-ease(p,.4,.43))}
      <g transform="translate({lx} {ly}) rotate({-64*tip}) scale(.82) translate(27 25)">
        {@render measuringCup(1-fill,oil)}
        <text x="-8" y="14" text-anchor="middle" stroke="none" fill="#465b57" font-size="8" font-family="sans-serif" font-weight="bold">US qt</text>
      </g>
    {/if}
    <g transform="translate(3 -10)">{@render thermometer(.65+.35*ease(p,.47,.81),`${Math.round(mix(24,185,ease(p,.48,.94)))}°C`)}</g>
  {:else}
    {@const trayExit=step===5?1:ease(p,.71,.83)}
    <g transform="translate({panX-219*pack} {panY}) scale(.68 .84) translate(-146 -120)">{@render pan(1,1)}</g>
    {#if trayExit<1}<g transform="translate({238+173*trayExit} 64) scale(.98 .95)">{@render plate()}</g>{/if}
    <g transform="translate({-73*pack} {-14*pack})">{@render drainPlate(.58*ease(removal(0),.8,1)+.42*ease(removal(1),.8,1))}</g>
    {#each batch as b (b)}
      {@const m=movement(b)}
      {@const entry=step===4 && p>=(b===0?.012:.505) && m.t<.485}
      {@const lifting=m.out>0 && m.out<1}
      {@const reach=entry?ease(m.t,0,.085):ease(m.out,0,.18)}
      {@const withdraw=entry?ease(m.t,.34,.48):ease(m.out,.79,1)}
      {#if entry || lifting}
        <g transform="translate({m.x-17*(1-reach)-17*withdraw} {m.y+4-27*(1-reach)-26*withdraw}) rotate({-10*withdraw}) scale(-.87 .87)" opacity={reach*(1-withdraw)}>{@render slotted()}</g>
      {/if}
      {#each sticks as i (i)}
        <g transform={stickPose(b,i,m)}>{@render fry(b*9+i,m.cooked)}</g>
      {/each}
      {#if m.spread>0 && m.carry<.17}
        <g fill="none" stroke="#fff0b0" stroke-width="1.2" opacity={m.spread*(1-ease(m.carry,0,.17))}>
          {#each sticks as i (i)}
            {@const wave=(p*9+i*.34)%1}
            <ellipse cx={panX+panSites[i][0]+(i%2?11:-13)} cy={panY+panSites[i][1]*.66+2-3*wave} rx={1+2*wave} ry={.8+1.15*wave} opacity={1-wave}/>
          {/each}
        </g>
      {/if}
      {#if m.carry>0 && m.carry<.54}
        {#each [0,1,2] as d (d)}
          {@const drip=part(m.carry,.04+d*.087,.25+d*.092)}
          {#if drip>0 && drip<1}<ellipse cx={m.x-6-d*3.1} cy={mix(m.y+7,panY+4,drip*drip)} rx="1.55" ry="2.9" fill="#e2c36e" stroke="#bea15b" stroke-width=".6"/>{/if}
        {/each}
      {/if}
    {/each}
    {#if step===4}
      {@const t=batchTime(p<.51?0:1)}
      <g opacity={ease(t,.29,.41)-ease(t,p<.51?.64:.91,p<.51?.77:1)}>{@render timer('5 min',ease(t,.39,p<.51?.63:.9))}</g>
    {/if}
  {/if}
</g>
