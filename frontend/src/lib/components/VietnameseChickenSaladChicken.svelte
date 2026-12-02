<svelte:options namespace="svg" />
<script lang="ts">
  import ChickenBreast, { breastOutline } from './ChickenBreast.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner, fork, ripples } from './CarbonaraFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const sides=[-1,1];
  const seam=(j:number,x:number)=>-47+j*6.7-.28*x+1.5*Math.sin(.11*x+.48*j)+.6*Math.sin(.34*x-.28*j);
  const xs=Array.from({length:16},(_,i)=>-65+i*9);
  const lines=Array.from({length:16},(_,j)=>xs.map(x=>`${x},${seam(j,x)}`));
  const strips=lines.slice(0,-1).map((line,i)=>({i,points:[...line,...lines[i+1].toReversed()].join(' '),top:line.join(' ')}));
  const targets=[[-27,-20],[-13,-7],[2,5],[19,19],[32,24]];
</script>

<defs>
  <filter id="{id}-blanched" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="1.9 0 0 0 -.49  0 2.05 0 0 -.34  0 0 2.25 0 -.21  0 0 0 1 0"/></filter>
  <g id="{id}-poached" transform="translate(-153 -122)" filter="url(#{id}-blanched)"><ChickenBreast cooked/></g>
  <clipPath id="{id}-flesh"><path d={breastOutline} transform="translate(-153 -122)"/></clipPath>
</defs>

{#if step===8}
  {@const load=2*part(p,.035,.43)}
  {@const cook=ease(p,.39,.69)}
  {@const first=part(p,.67,.835)}
  {@const second=part(p,.84,.965)}
  {@const inspect=ease(p,.44,.67)}
  <g transform="translate({186-25*inspect} 113) scale({1+.28*inspect}) translate(-186 -113)">
  <g transform="translate(186 113) scale(1.05) translate(-160 -112)">{@render burner(160,166,.55)}<SoupVessel fill="#a1c6c5"/></g>
  <g transform="translate({54-110*ease(p,.42,.55)} 83) scale(.58 .86)" opacity={1-ease(p,.42,.55)}>{@render plate()}</g>
  {#each sides as s,i (s)}
    {@const f=part(load-i)}
    {@const move=ease(f,.22,.75)}
    {@const set=ease(f,.65,.79)}
    {@const x=mix(55+s*8,186+s*29.5,move)}
    {@const y=mix(81+s*9,113+s*2.7,move)-36*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) rotate({s*(6-4*move)}) scale({.59-.09*set} {.45-.17*set})">
      {#if cook<1}<g transform="translate(-153 -122)"><ChickenBreast/></g>{/if}
      {#if cook>0}<use href="#{id}-poached" opacity={cook}/>{/if}
    </g>
    {#if load>=i && f<1}
      {@const close=ease(f,.10,.21)-ease(f,.75,.86)}
      <g transform="translate({x+17*ease(f,.81,1)} {y-2-22*(1-ease(f,0,.12))-28*ease(f,.81,1)}) scale(.69)" opacity={ease(f,0,.09)-ease(f,.87,1)}>{@render tongs(1-close)}</g>
    {/if}
  {/each}
  <ellipse cx="186" cy="113" rx="64" ry="16.2" fill="#8ebfc4" stroke="none" opacity={.15*ease(load,.7,.84)}/>
  <g transform="translate(186 113) scale(1.12)">{@render ripples(p,.45)}</g>
  <g opacity=".61">{@render steam(200,88,p)}</g>
  {#if first>0 && first<1}<g transform="translate(143 110) scale(.82) translate(-171 -134)" opacity={1-ease(first,.79,1)}>{@render thermometer(.68+.32*part(first,0,.57),'74°C')}</g>{/if}
  {#if second>0}<g transform="translate(201 115) scale(.82) translate(-171 -134)">{@render thermometer(.68+.32*second,'74°C')}</g>{/if}
  </g>
{:else if step===9}
  {@const clock=10*part(p,.10,.96)}
  {@const k=Math.min(9,Math.floor(clock))}
  {@const f=clock-k}
  {@render board()}
  {#each sides as s,b (s)}
    <g transform="translate({160+s*64} 122) scale(.86 .80)">
      {#each strips as strip (strip.i)}
        {@const group=Math.floor(strip.i/3)}
        {@const loose=ease(clock,5*b+group+.22,5*b+group+.70)}
        {@const dx=(strip.i%2?9:-12)*loose}
        <clipPath id="{id}-band{b}-{strip.i}"><polygon points={strip.points}/></clipPath>
        <g transform="translate({dx} {(strip.i-7)*2.12*loose-.28*dx})" clip-path="url(#{id}-band{b}-{strip.i})">
          <use href="#{id}-poached"/>
          {#if loose>0}<g clip-path="url(#{id}-flesh)" opacity={loose}><polyline points={strip.top} fill="none" stroke="#af8f6c" stroke-width="2.35"/><polyline points={strip.top} transform="translate(0 1.7)" fill="none" stroke="#fff0d4" stroke-width="1.3"/></g>{/if}
        </g>
      {/each}
    </g>
  {/each}
  <g opacity={.48*(1-ease(p,.005,.11))}>{@render steam(94,90,p)}{@render steam(224,90,p)}</g>
  {#if p>.055 && p<.995}
    {@const enter=ease(p,.055,.10)-ease(p,.96,.995)}
    {@const reset=ease(f,.79,1)}
    {@const next=Math.min(9,k+1)}
    {@const x=mix((k<5?96:224)+targets[k%5][0]*.86,(next<5?96:224)+targets[next%5][0]*.86,reset)}
    {@const y=122+.80*mix(targets[k%5][1],targets[next%5][1],reset)}
    {@const grip=ease(f,.04,.22)-ease(f,.72,.90)}
    {@const pull=ease(f,.22,.7)*(1-reset)}
    {#each sides as s (s)}<g transform="translate({x+s*(5.2+13*pull)} {y-.28*s*13*pull-15*(1-grip)-25*(1-enter)}) scale({s*.68} .68)" opacity={enter}>{@render fork()}</g>{/each}
  {/if}
{/if}
