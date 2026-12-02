<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { pot, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { definitions, surface, portion, portions, seasonedColor } from './SalmonNoodleSoupFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bowls=[[168,88],[263,88],[162,144],[257,144]];
  const table=[[85,77],[235,77],[79,143],[229,143]];
  const garnish=sites(10);
  const enter=$derived(step===11?ease(p,.005,.159):1);
  const serve=$derived(step===11?4*part(p,.156,.842):4);
  const plateUp=$derived(step===11?ease(p,.844,.988):1);
  const scoop=(j:number)=>ease(serve-j,.145,.269);
  const remaining=$derived(1-(scoop(0)+scoop(1)+scoop(2)+scoop(3))/4);
  const px=$derived(mix(212.2,68,enter)-113*plateUp);
  const py=$derived(mix(110,91,enter));
  const ps=$derived(mix(.88,.55,enter));
  const bs=$derived(mix(.624,.89,plateUp));
  const bx=(j:number)=>mix(bowls[j][0]+240*(1-enter),table[j][0],plateUp);
  const by=(j:number)=>mix(bowls[j][1],table[j][1],plateUp);
  const level=$derived(5*(1-remaining));
</script>

{#snippet dish(j:number)}
  {@const fill=ease(serve-j,.65,.849)}
  <g transform="translate({bx(j)} {by(j)}) scale({bs})">
    {@render bowl()}
    {#if fill>0}{@render surface(0,2.4*(1-fill),63*Math.sqrt(fill),13.1*Math.sqrt(fill),seasonedColor,1)}{/if}
  </g>
{/snippet}

{#snippet ladleful(j:number)}
  {@const f=part(serve-j)}
  {@const dip=ease(f,.021,.141)}
  {@const load=scoop(j)}
  {@const move=ease(f,.275,.595)}
  {@const tilt=ease(f,.596,.718)-ease(f,.831,.946)}
  {@const fall=part(f,.645,.846)}
  {@const withdraw=ease(f,.94,.995)}
  {@const sx=px+ps*portions[j][0]*Math.sqrt(remaining)}
  {@const sy=py+ps*(level+portions[j][1]*Math.sqrt(remaining))}
  {@const x=mix(sx,bx(j)-8,move)+17*withdraw}
  {@const y=mix(sy,by(j)-22,move)-17*(1-dip)-14*Math.sin(Math.PI*move)-7*withdraw}
  {@const angle=44*tilt-22*(1-dip)}
  {@const lipX=x+12*Math.cos(angle*Math.PI/180)}
  {@const lipY=y+12*Math.sin(angle*Math.PI/180)}
  {#if f>0 && f<1}
    {@render jet(f,.583,.785,lipX,lipY,bx(j),by(j),seasonedColor,5.6)}
    <g transform="translate({x} {y}) rotate({angle}) scale(.96) translate(11 1)" opacity={ease(f,0,.045)-ease(f,.919,1)}>
      <KitchenLadle full={load-ease(f,.605,.83)} liquid={seasonedColor}/>
    </g>
  {/if}
  <g transform="translate({mix(mix(sx,x+9*tilt,load),bx(j),fall)} {mix(mix(sy,y-1+5*tilt,load),by(j)-.4,fall*fall)}) rotate({angle*load*(1-fall)}) scale({mix(mix(ps,.31,load),1.69*bs,fall)} {mix(mix(ps,.35,load),1.03*bs,fall)})">
    {@render portion(id,j)}
  </g>
{/snippet}

{#snippet finish()}
  {@const time=4*part(p,.012,.929)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const go=ease(f,0,.25)}
  {@const leave=ease(p,.928,.99)}
  {@const x=mix(n?bx(n-1)+4:161,bx(n)+4,go)+105*leave}
  {@const y=mix(n?by(n-1)-41:41,by(n)-41,go)-11*Math.sin(Math.PI*go)-59*leave}
  {@const angle=31*(ease(f,.22,.38)-ease(f,.80,.98))+3*Math.sin(6*Math.PI*part(f,.38,.77))}
  {@const a=angle*Math.PI/180}
  <!-- The reserved chopped coriander travels on its board; tip only one
       portion over each bowl, leaving the rest in place until its turn. -->
  {#if leave<1}<g transform="translate({x} {y}) rotate({angle}) scale(.30) translate(-284 -127)" opacity={1-leave}>{@render board()}</g>{/if}
  {#each portions as pos,j (pos)}
    {#each garnish as d (d.i)}
      {@const release=.41+d.i*.033}
      {@const slide=ease(time-j,release-.16,release)}
      {@const drop=part(time-j,release,release+.19)}
      {@const dx=(-18-8*j+9*d.x)*(1-slide)}
      {@const dy=(-1+1.6*(j%2)+3.3*d.y)*(1-slide)}
      {@const tx=bx(j)+41*d.x*(j%2?-1:1)}
      {@const ty=by(j)+9*d.y-.7}
      <g transform="translate({mix(x+dx*Math.cos(a)-dy*Math.sin(a),tx,drop)} {mix(y+dx*Math.sin(a)+dy*Math.cos(a),ty,drop*drop)}) rotate({d.angle+angle*(1-drop)}) scale({mix(.49,.85,drop)})">{@render chopped()}</g>
    {/each}
  {/each}
{/snippet}

{@render definitions(id)}
{#if step===11 && plateUp<1}
  {#if enter<1}<g transform="translate({67-88*enter} 110) scale(.88) translate(-160 -110)" opacity={1-enter}>{@render burner(160,182,0)}</g>{/if}
  <g transform="translate({px} {py}) scale({ps}) translate(-160 -110)" opacity={1-plateUp}>
    {@render pot('#88786b')}
    {#if remaining>0}{@render surface(160,110+level,77.5*Math.sqrt(remaining),19.6*Math.sqrt(remaining),seasonedColor,1)}{/if}
    <g opacity={.45*remaining}>{@render steam(205,89,p)}</g>
  </g>
{/if}
{#each bowls as xy,j (xy)}{@render dish(j)}{/each}
{#each portions as pos,j (pos)}
  {@render ladleful(j)}
  {#if serve-j>.68}<g opacity={.43*ease(serve-j,.68,1)}>{@render steam(bx(j)+9,by(j)-14,p+j*.19)}</g>{/if}
{/each}
{#if step===12}{@render finish()}{/if}
