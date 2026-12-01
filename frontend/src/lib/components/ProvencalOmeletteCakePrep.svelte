<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Scallions from './CurryWithZucchiniChickpeasAndMushroomsPrep.svelte';
  import Chilli from './ChiliConCarnePrep.svelte';
  import { board, bowl, sieve, zucchini, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pepperBack } from './PaprikaCreamPorkStewFood.svelte';
  import { jar } from './TarbesSaladFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const columns=Array.from({length:18},(_,i)=>i);
  const edges=[-17,-3,3,17];
  const greenRows=[108,140], redRows=[98,126,150];
  const start=75, pitch=9;
</script>

{#snippet row(red:boolean,index:number)}
  {#if !red}
    <g transform="translate(87 0) scale(1.55 .98)">{@render zucchini()}</g>
  {:else if index<2}
    {#each [117,195] as x (x)}<g transform="translate({x} 0) scale(.83 .54)">{@render pepperBack(1)}</g>{/each}
  {:else}
    {#each [118,197] as x (x)}<g transform="translate({x} 1) scale(.77 .67)"><path d="M-48 -4Q-51-13-37-11Q-16-9 4 0Q24 6 46 -6Q34 10 14 9Q-5 10-28 2Z" fill="#d65e42" stroke="#9c4134"/><path d="M-42 -6Q-27 -5-7 2T34 2" fill="none" stroke="#f49b74" stroke-width="2.6"/></g>{/each}
  {/if}
{/snippet}

{#snippet dice(red:boolean)}
  {@const rows=red?redRows:greenRows}
  {@const longs=part(p,.035,.29)*rows.length*2}
  {@const pass=Math.min(rows.length*2-1,Math.floor(longs))}
  {@const across=part(p,.315,.96)*(columns.length-1)}
  {@const k=Math.min(columns.length-2,Math.floor(across))}
  {@const f=across-k}
  {@render board()}
  {#each rows as y,r (y)}
    <defs><g id="{id}-row{r}">{@render row(red,r)}</g></defs>
    {#each [0,1,2] as b (b)}
      {@const split1=ease(longs-2*r,.73,.96)}
      {@const split2=ease(longs-2*r-1,.73,.96)}
      {@const gap=b===0?-2.4*split1:b===2?2.4*split2:0}
      {@const contact=(y+gap+(edges[b]+edges[b+1])/2-65)/111*.57+.06}
      {@const count=k+Number(f>=contact)}
      <g transform="translate(0 {y+gap})">
        {#if count<17}
          <clipPath id="{id}-tail-{r}-{b}"><rect x={start+count*pitch} y={edges[b]} width={(18-count)*pitch} height={edges[b+1]-edges[b]}/></clipPath>
          <use href="#{id}-row{r}" clip-path="url(#{id}-tail-{r}-{b})"/>
        {/if}
        {#each columns as c (c)}
          {#if c<count || (c===17 && count===17)}
            {@const release=ease(across-Math.min(c,16),contact,contact+.22)}
            {@const dx=c===17?2*release:-1.85*(Math.max(0,k-c)+ease(f,contact,contact+.22))}
            {@const center=start+(c+.5)*pitch}
            {@const mid=(edges[b]+edges[b+1])/2}
            {@const jitter=((c*7+r*3+b*5)%11)-5}
            <clipPath id="{id}-piece-{r}-{b}-{c}"><rect x={start+c*pitch} y={edges[b]} width={pitch} height={edges[b+1]-edges[b]} /></clipPath>
            <g transform="translate({dx+(b-1)*3*release} {((b-1)*1.8+jitter*.84)*release}) rotate({jitter*5.5*release} {center} {mid})">
              <use href="#{id}-row{r}" clip-path="url(#{id}-piece-{r}-{b}-{c})"/>
              {#if !red && c>=2 && c<=16}
                <path d="M{start+c*pitch+.8} {b===0?-6:b===1?-2.6:3.3}l6.9 -.2 -.6 {b===1?4.7:2.4} -5.7 .3Z" fill={b===1?'#e1e4a9':'#c6d995'} stroke="none" opacity={release}/>
              {/if}
            </g>
          {/if}
        {/each}
        {#if b<2 && longs>r*2+b && across===0}
          {@const a=ease(longs-r*2-b,.08,.72)}
          <path d="M{start+14} {edges[b+1]}h{(red?126:138)*a}" fill="none" stroke={red?'#f7a16d':'#cedd9d'} stroke-width="1.1" opacity={1-ease(longs-r*2-b,.72,.95)} />
        {/if}
      </g>
    {/each}
  {/each}
  {#if p<=.31}
    {@const phase=longs-pass}
    {@const cut=ease(phase,.08,.72)}
    {@const ry=rows[Math.floor(pass/2)]+edges[1+pass%2]}
    <g opacity={1-ease(p,.29,.31)}><ChefKnife transform="translate({mix(start,start+18*pitch,cut)} {ry-18*(1-ease(phase,0,.08))-16*ease(phase,.73,.98)}) scale(-.53 .53) translate(48 22)"/></g>
  {:else if p<.99}
    {@const x=start+pitch*(k+1+ease(f,.85,1))}
    {@const y=f<.63?65+111*part(f,.06,.63):176-111*ease(f,.64,.85)}
    <g opacity={ease(p,.31,.32)-ease(p,.96,.99)}><ChefKnife transform="translate({x} {y}) rotate(-105) scale(.69) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet drain()}
  {@const tilt=ease(p,.025,.32)-ease(p,.76,.96)}
  {@const away=ease(p,.76,.99)}
  {@const angle=-119*tilt}
  {@const rad=angle*Math.PI/180}
  {@const x=138+30*tilt+90*away}
  {@const y=65-14*tilt-33*away}
  <g transform="translate(158 148) scale(1.05 .83)">{@render bowl()}<ellipse rx={57*ease(p,.27,.87)} ry={11*ease(p,.27,.87)} fill="#d5ac80" stroke="none"/></g>
  <g transform="translate(157 106) scale(.98 .81)">{@render sieve()}</g>
  {#if p>.2 && p<.94}
    {@const flow=ease(p,.2,.29)-ease(p,.69,.79)}
    <path d="M{x} {y}Q160 81 153 104" stroke="#eac39a" stroke-width={5*flow} fill="none"/>
    {#each [-10,0,9] as offset (offset)}<path d="M{157+offset} {135-(offset%2)} l-1 {12*ease(p,.26,.40)}" stroke="#e8c599" stroke-width="1.6" opacity={ease(p,.26,.4)-ease(p,.79,.94)} />{/each}
  {/if}
  <g transform="translate({x} {y}) rotate({angle}) scale(.78) translate(0 78)" opacity={1-away}>{@render jar(1-ease(p,.22,.71),0,0,0,0)}</g>
  {#each [0,1,2,3] as i (i)}
    {@const slide=ease(p,.22+i*.099,.34+i*.099)}
    {@const fall=ease(p,.32+i*.099,.48+i*.099)}
    {@const depth=(20+i*11)*(1-slide)}
    <g transform="translate({mix(x-depth*Math.sin(rad),134+(i%2)*38,fall)} {mix(y+depth*Math.cos(rad),102+Math.floor(i/2)*6,fall*fall)}) rotate({angle*(1-fall)+(-12+i*7)*fall}) scale({mix(.38,.47,fall)} {mix(.28,.29,fall)})">{@render pepperBack(1)}</g>
  {/each}
{/snippet}

{#snippet garlicClove()}
  {@const skin=ease(p,.08,.28)}
  {@const move=ease(p,.29,.44)}
  {#if p>=.29}
    <mask id="{id}-handover"><rect width="320" height="200" fill="white"/>{#if move<1}<rect x="77" y="34" width="30" height="33" fill="black"/>{/if}</mask>
    <g opacity={move} mask="url(#{id}-handover)"><Chilli step={6} progress={part(p,.44,1)}/></g>
  {/if}
  {#if move<1}
    <g opacity={1-move}>{@render board()}</g>
    <g transform="translate({mix(165,91,move)} {mix(125,55,move)}) scale({mix(1.42,.52,move)}) rotate({-14*move})">
      {@render garlic()}
      {#each [-1,1] as side (side)}<g transform="translate({side*30*skin} {7*skin}) rotate({side*34*skin})" opacity={1-move}>
        <path d={side===-1?'M9 -26Q-1 -18-11 -15Q-22 -8-16 4Q-13 12-4 9Q-8 -4 0 -12Z':'M9 -26Q19 -14 15 0Q10 10-4 10Q-6 -4 1 -12Z'} fill={side===-1?'#cba582':'#e0c3a6'} stroke="#b68c6e" stroke-width="1.3"/>
      </g>{/each}
    </g>
    <g opacity={1-ease(p,.23,.31)}><ChefKnife transform="translate({169+23*skin} {103+11*ease(p,0,.08)-13*skin}) rotate(-22) scale(.58) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===3}{@render dice(false)}
{:else if step===4}<Scallions step={9} progress={.45+.55*p}/>
{:else if step===8}{@render drain()}
{:else if step===9}<Chilli step={4} progress={.668*p}/>
{:else if step===10}{@render dice(true)}
{:else if step===11}{@render garlicClove()}{/if}
