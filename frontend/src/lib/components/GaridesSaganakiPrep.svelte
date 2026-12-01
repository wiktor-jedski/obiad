<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import { sprig, chopped } from './ChickenCouscousFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cols=[0,1,2,3],rows=[0,1];
  const pores=[[6,7],[18,33],[33,20],[47,34],[42,8],[66,28],[71,9],[83,37],[94,14],[14,45],[55,47],[88,3]];
  const rowSplit=$derived(ease(p,.215,.275));
  function cuts(row:number){return 3*part(p,row===0?.285:.625,row===0?.61:.95);}
  function shift(row:number,col:number){
    const t=cuts(row);
    let x=0;
    for(let n=0;n<3;n++) if(n>=col)x-=9*ease(t,n+.56,n+.88);
    return x+(col===3?4*ease(t,2.56,2.88):0);
  }
</script>

{#snippet parsley()}<g transform="scale(1.19)">{@render sprig()}</g>{/snippet}
{#snippet leaves(i:number)}
  {#each [-6,0,6] as y (y)}<g transform="translate({((y+6)/6)%2?1:-2} {y}) rotate({27*i+y*8}) scale(.89)">{@render chopped()}</g>{/each}
{/snippet}
{#if step===3}
  <g transform="translate(-8 29) scale(.60 .80)"><OnionPrep action="dice" progress={p}/></g>
  <g transform="translate(161 42) scale(.50 .73)">{@render board()}</g>
  <g transform="translate(239 129) scale(.80)"><Slices progress={p} whole={parsley} section={leaves} count={7}/></g>
{:else if step===9}
  {@render board()}
  <defs>
    <g id="{id}-top"><rect width="100" height="50" fill="#fff9e6" stroke="none"/>
      {#each pores as [x,y],i (x)}<ellipse cx={x} cy={y} rx={i%3+1} ry={1.3+i%2} fill="#ddcfb3" stroke="none"/>{/each}
      <path d="M0 50V0h100 M0 50h100V0" stroke="#b6a48b" stroke-width="1.5" fill="none"/>
    </g>
  </defs>
  <!-- Clip the same porous top at the lengthwise pass, then cross-cut each strip. -->
  <g transform="translate(122 96)">
    {#each rows as row (row)}
      {#each cols as col (col)}
        {@const x=25*col-9*row+shift(row,col)}
        {@const y=15*row+(row?14:-12)*rowSplit}
        {@const notch=col===3?1:ease(cuts(row),col+.53,col+.82)}
        {@const front=row===1?1:rowSplit}
        <g transform="translate({x} {y})" stroke-width="1.25">
          {#if notch>0}<path d="M25 0 L16 15 v15 l9 -15Z" fill="#d5c7ac" stroke="#b3a68e" opacity={notch}/>{/if}
          {#if front>0}
            <path d="M-9 15h25v15H-9Z" fill="#ecdfc5" stroke="none"/>
            <path d="M-9 15h25 m-25 15h25" stroke="#baa98d"/>
            {#if col===0 || cuts(row)>col-.44}<path d="M-9 15v15" stroke="#b7a58d"/>{/if}
            {#if notch>0}<path d="M16 15v15" stroke="#b7a58d" opacity={notch}/>{/if}
            <path d="m-4 19 1.4 -.8 m9 8 1.1 -.4" stroke="#ccbc9d"/>
          {/if}
          <g transform="matrix(1 0 -.36 .6 0 0) translate({-25*col} {-25*row})">
            <clipPath id="{id}-cube-{row}-{col}"><rect x={col*25} y={row*25} width="25" height="25"/></clipPath>
            <use href="#{id}-top" clip-path="url(#{id}-cube-{row}-{col})"/>
          </g>
        </g>
      {/each}
    {/each}
  </g>
  {#if p<.285}
    {@const slice=ease(p,.045,.215)}
    <g opacity={1-ease(p,.245,.285)}><ChefKnife transform="translate({221-111*slice} {111-16*(1-ease(p,0,.045))-15*ease(p,.22,.28)}) rotate(-14) scale(.63) translate(48 22)"/></g>
  {:else if p<.99}
    {@const row=p<.625?0:1}
    {@const t=cuts(row)}
    {@const k=Math.min(2,Math.floor(t))}
    {@const f=t-k}
    {@const move=part(f,.08,.56)-ease(f,.64,.82)}
    {@const x=122-9*row+25*(1+mix(k,Math.min(2,k+1),ease(f,.78,1)))}
    {@const y=96+15*row+(row?14:-12)}
    <g opacity={1-ease(p,.95,.99)}><ChefKnife transform="translate({x+5-14*move} {y-12+29*move}) rotate(-61) scale(.54) translate(48 22)"/></g>
  {/if}
{/if}
