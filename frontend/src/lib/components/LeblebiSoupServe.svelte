<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { onionBit } from './CarbonadaCriollaFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { base, beans, broth, chickpea, dice } from './LeblebiSoupFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const color=broth(1);
  const scoops=[-1,1] as const;
  const load=(x:number)=>x<-.29?0:x>.33?1:-1;
  const portions=scoops.map((_,j)=>beans.filter(b=>load(b.x)===j));
  const remaining=beans.filter(b=>load(b.x)<0);
  const place=$derived(ease(p,.018,.155));
  const close=$derived(ease(p,.865,.98));
  const count=$derived(2*part(p,.156,.86));
  const potX=$derived(mix(160,84,place)-168*close);
  const potY=$derived(mix(93,92,place));
  const potS=$derived(mix(1,.57,place));
  const bx=$derived(mix(359,222,place)-62*close);
  const by=$derived(123-15*close);
  const size=$derived(1.02+.27*close);
  const fill=$derived(.5*(ease(count,.661,.84)+ease(count,1.661,1.84)));
  const taken=$derived(.5*(ease(count,.16,.28)+ease(count,1.16,1.28)));
</script>

{#snippet source()}
  <g transform="translate({potX} {potY}) scale({potS}) translate(-160 -93)">
    {@render base(.30*(1-place),1,1,1+.65*taken)}
    {#each dice as d (d.i)}<g transform="translate({160+79*d.x} {93+16*d.y}) rotate({d.angle}) scale(.57 .52)" opacity=".46">{@render onionBit(1)}</g>{/each}
    {#each remaining as b (b.i)}<g transform="translate({160+80*b.x} {94+16*b.y+.6*Math.sin(p*12+b.i)}) rotate({b.angle}) scale(1.08)">{@render chickpea()}</g>{/each}
    {#each dice as d (d.i)}<circle cx={176+d.x*22} cy={94+9*d.y} r=".95" stroke="none" fill="#614936" opacity=".8"/>{/each}
    <g opacity=".73">{@render steam(170,73,p)}</g>
  </g>
{/snippet}

{#snippet dish()}
  <g transform="translate({bx} {by}) scale({size})" opacity={place}>
    <g transform="translate(0 41) scale(1.18 .76)">{@render plate()}</g>
    {@render bowl()}
    {#if fill>0}
      {@const radius=Math.sqrt(fill)}
      <ellipse cx={-7*(1-radius)} cy={3.5*(1-radius)} rx={63.5*radius} ry={13.7*radius} fill={color} stroke="none"/>
      <g transform="scale({radius})" opacity={fill}>
        <path d="M-51 -3q8 -3 13 -3m43 16q13 1 23 -2m14 -13 8 2" stroke="#e9b46b" stroke-width="1.5" fill="none"/>
        {#each dice as d (d.i)}<ellipse cx={53*d.x} cy={10*d.y} rx={d.i%3?1.1:2.1} ry=".82" stroke="none" fill={d.i%3?'#76533a':'#d99d57'}/>{/each}
      </g>
    {/if}
  </g>
{/snippet}

{#snippet transfer(j:number,side:number)}
  {@const t=part(count-j)}
  {@const dip=ease(t,.02,.17)}
  {@const take=ease(t,.16,.28)}
  {@const move=ease(t,.28,.59)}
  {@const tilt=ease(t,.59,.74)-ease(t,.82,.95)}
  {@const leave=ease(t,.84,.99)}
  {@const sx=potX+side*41*potS}
  {@const sy=potY+potS*(1+.4*j)}
  {@const lx=mix(sx,bx-11,move)+17*leave}
  {@const ly=mix(sy,by-34,move)-26*(1-dip)-21*Math.sin(Math.PI*move)-35*leave}
  {@const angle=42*tilt-16*(1-dip)}
  {@const a=angle*Math.PI/180}
  {@const lipX=lx+12*Math.cos(a)}
  {@const lipY=ly+12*Math.sin(a)}
  {@const front=part(t,.612,.66)}
  {@const tail=part(t,.798,.846)}
  {#if front>tail}<path d="M{lipX} {lipY}Q{lipX+4} {lipY+9} {bx-4} {by+2}" pathLength="1" stroke-dasharray="{front-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={color} stroke-width="6.4"/>{/if}
  {#if t>0 && t<1}
    <g transform="translate({lx} {ly}) rotate({angle}) translate(11 1)" opacity={ease(t,0,.06)-ease(t,.90,.995)}><KitchenLadle full={take-ease(t,.64,.82)} liquid={color}/></g>
  {/if}
  {#each portions[j] as b,k (b.i)}
    {@const release=.61+.014*k}
    {@const tip=ease(t,release-.065,release)}
    {@const fall=part(t,release,release+.09)}
    {@const spread=ease(t,release+.09,.94)}
    {@const u=mix(b.x*7,12,tip)}
    {@const v=b.y*1.6*(1-tip)}
    {@const x=mix(potX+80*potS*b.x,lx+u*Math.cos(a)-v*Math.sin(a),take)}
    {@const y=mix(potY+potS*(1+16*b.y),ly+u*Math.sin(a)+v*Math.cos(a)-1,take)}
    {@const tx=bx+size*mix(-4,side*(3+52*Math.abs(b.y))*(k%3===0?-.63:1),spread)}
    {@const ty=by+size*mix(2,9*Math.sin(b.i*2.4),spread)}
    <g transform="translate({mix(x,tx,fall)} {mix(y,ty,fall*fall)}) rotate({b.angle+23*fall}) scale({mix(mix(potS*1.08,.67,take),size*1.02,fall)})">{@render chickpea()}</g>
  {/each}
{/snippet}

{@render source()}{@render dish()}
{#each scoops as side,j (side)}{@render transfer(j,side)}{/each}
{#if fill>0}<g opacity={Math.min(1,2*fill)} transform="translate({bx} {by-16*size}) scale({size})">{@render steam(-20,0,p)}{@render steam(23,1,p+.3)}</g>{/if}
