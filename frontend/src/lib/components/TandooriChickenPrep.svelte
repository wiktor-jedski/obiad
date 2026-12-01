<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { peeledGinger } from './KidneyBeanCurryFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { rackSites, slitStarts, shallowDish, joint, shreds } from './TandooriChickenFood.svelte';
  let {step, progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const centers=[51,111,171,231], xs=[-2,12,25,37,50,62,77], ys=[-51,-32,-20,-9,7];
  const rows=ys.slice(0,-1), cols=xs.slice(0,-1);
  const rowEdges=[[21,55],[7,67],[2,72],[0,74]];
  const rootBits=sites(46);
  function bladeX(k:number){return centers[Math.floor(k/5)]+.64*xs[1+k%5]}
</script>

{#snippet squeeze()}
  {@const t=4*part(p,.035,.94)}
  {@const juice=[0,1,2,3].reduce((v,i)=>v+.25*ease(t-i,.567,.81),0)}
  {@const active=Math.min(3,Math.floor(t))}
  {@const stroke=part(t-active,.16,1)}
  {@const clamp=ease(stroke,.12,.43)-ease(stroke,.57,.79)}
  <g transform="translate(160 128)">{@render shallowDish(juice)}</g>
  <g transform="translate(82 52) scale(.77 .79)">{@render plate()}</g>
  <g transform="translate(193 70)" stroke="#566f72" stroke-width="1.7">
    <path d="M-25 -1q1 23 22 24q20 1 27 -18l64 2q7 0 7 -5q0 -4 -6 -5l-67 -2Z" fill="#87a8a9"/>
    <ellipse rx="25" cy="-1" ry="7" fill="#c6d9cd"/>
    <path d="M-9 18l1 1m5 1h2m5 -1 1 -.5" stroke="#526a6a" stroke-width="2.4"/>
  </g>
  {#each [0,1,2,3] as i (i)}
    {@const f=part(t-i)}
    {@const lift=ease(f,0,.16)}
    {@const x=mix(43+i*26,193,lift)}
    {@const y=mix(48+(i%2)*2,66,lift)-29*Math.sin(lift*Math.PI)}
    {@render lemonSqueeze(part(f,.16,1),x,y,128,.47+.41*lift)}
    {#if f>.565 && f<.89}<ellipse cx="191" cy="128" rx={2+17*part(f,.565,.89)} ry={1+4*part(f,.565,.89)} stroke="#efd987" fill="none" opacity={1-part(f,.565,.89)}/>{/if}
  {/each}

  <g transform="translate(193 70)" stroke="#526b6e" stroke-width="1.5">
    <path d="M-25 -1q9 9 25 8q18 1 25 -8q-5 18 -24 22q-19 -.5 -26 -22Z" fill="#94b7b6"/>
    <path d="M-18 6q6 7 11 8" stroke="#e0eade" fill="none" stroke-width="2"/>
    <g transform="rotate({-28+27*clamp} -25 -3)">
      <path d="M-25 -6q13 -6 33 -4l79 -2q7 0 7 5q0 4 -6 4l-65 3q-3 9 -15 10q-15 1 -21 -7l-12 -1Z" fill="#b9cdc8"/>
      <path d="M-11 -7q11 -2 23 -1m18 .1 50 -.6" fill="none" stroke="#eaf0e0" stroke-width="2.4"/>
    </g>
    <circle cx="-25" cy="-3" r="3.3" fill="#dbe1cf"/>
  </g>
{/snippet}

{#snippet fineOnion()}
  {@const length=3*part(p,.025,.32)}
  {@const across=20*part(p,.35,.95)}
  {@render board()}
  <defs><g id="{id}-bulb" class="red-onion">{@render onionHalf()}</g></defs>
  {#each centers as cx,h (cx)}
    {@const passExit=.10+.66*(284-cx)/247}
    <g transform="translate({cx} 139) scale(.64 .84)">
      {#each rows as top,r (top)}
        {@const bottom=ys[r+1]}
        {@const rowShift=3*(Number(r>0)*ease(length,passExit,passExit+.13)+Number(r>1)*ease(length,1+passExit,1.13+passExit)+Number(r>2)*ease(length,2+passExit,2.13+passExit))}
        {@const hit=.08+.51*(139+.84*(bottom+rowShift)-89)/66}
        {#each cols as left,c (left)}
          {@const contact=h*5+Math.min(c,4)+hit}
          {@const apart=ease(across,contact,contact+.22)}
          {#if apart<1}
            <clipPath id="{id}-cell-{h}-{r}-{c}"><rect x={left} y={top} width={xs[c+1]-left+.015} height={bottom-top+.015}/></clipPath>
            <g transform="translate(0 {rowShift})" clip-path="url(#{id}-cell-{h}-{r}-{c})" opacity={1-apart}><use href="#{id}-bulb"/></g>
          {/if}
          {#if apart>0 && left<rowEdges[r][1] && xs[c+1]>rowEdges[r][0]}
            {@const mid=(Math.max(left,rowEdges[r][0])+Math.min(xs[c+1],rowEdges[r][1]))/2}
            {@const offset=(3*c+7*r+2*h)%11-5}
            <g transform="translate({mid+(offset-4)*apart} {mix((top+bottom)/2+rowShift,-23+9*r+offset,apart)}) rotate({(offset*13+r*11)*apart}) scale(1.24 1.06)" opacity={apart}>{@render onionBit()}</g>
          {/if}
        {/each}
      {/each}
    </g>
  {/each}
  {#if p<.34}
    {@const k=Math.min(2,Math.floor(length))}
    {@const f=length-k}
    {@const returnTo=ease(f,.77,1)}
    <g opacity={1-ease(p,.31,.34)}><ChefKnife transform="translate({284-247*(part(f,.10,.76)-returnTo)} {139+.84*(ys[k+1]+3*k)-22*Math.sin(Math.PI*returnTo)-18*(1-ease(f,0,.1))}) rotate(-71) scale(.57) translate(48 22)"/></g>
  {:else if p<.99}
    {@const k=Math.min(19,Math.floor(across))}
    {@const f=across-k}
    <g opacity={ease(p,.34,.35)-ease(p,.95,.99)}><ChefKnife transform="translate({mix(bladeX(k),bladeX(Math.min(k+1,19)),ease(f,.77,1))} {89+66*(part(f,.08,.59)-ease(f,.63,.88))}) rotate(-106) scale(.63) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet slash()}
  {@const t=3*part(p,.035,.37)+45*part(p,.43,.96)}
  {@const k=Math.min(47,Math.floor(t))}
  {@const f=t-k}
  {@const i=Math.floor(k/3)}
  {@const j=k%3}
  {@const draw=part(f,.13,.69)}
  {@const reset=ease(f,.71,1)}
  <g transform="translate(160 119)">
    <g class="poultry-board" transform="scale(.99 1.15) translate(-160 -120)">{@render board()}</g>
    {#each rackSites as s,n (s)}
      {@const age=t-n*3}
      {@const cut=Math.min(3,Math.max(0,Math.floor(age)+part(age-Math.floor(age),.13,.69)))}
      <g transform="translate({s.x} {s.y}) scale(.85 .77)">{@render joint(cut)}</g>
    {/each}
    {#if p<.989}
      {@const next=Math.min(47,k+1)}
      {@const sx=rackSites[i].x+.85*(slitStarts[j]+6.8*draw)}
      {@const sy=rackSites[i].y+.77*(-3.5-.8*j+7.8*draw)}
      {@const nx=rackSites[Math.floor(next/3)].x+.85*slitStarts[next%3]}
      {@const ny=rackSites[Math.floor(next/3)].y+.77*(-3.5-.8*(next%3))}
      <g opacity={1-ease(p,.956,.989)}><ChefKnife transform="translate({mix(sx,nx,reset)} {mix(sy,ny,reset)-8*(1-ease(f,0,.13))-7*Math.sin(Math.PI*reset)-24*ease(p,.956,.989)}) rotate(-62) scale(.45) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#snippet grate()}
  {@const strokes=4*part(p,.035,.875)}
  {@const k=Math.min(3,Math.floor(strokes))}
  {@const f=strokes-k}
  {@const down=ease(f,.06,.57)-ease(f,.67,.95)}
  {@const consumed=(k+ease(f,.06,.57))/4}
  {@const edge=-37+75*consumed}
  {@const out=ease(p,.875,.98)}
  <g transform="translate(158 148) scale(1.22 1.19)">{@render plate()}</g>
  <g transform="translate({-5+45*out} {2-172*out})"><BoxGrater/>
    {#if consumed<1}
      <clipPath id="{id}-ginger"><rect x={edge} y="-30" width={39-edge} height="50"/></clipPath>
      <g transform="translate({175-12*down} {65+61*down}) rotate(-17) scale(.83) translate({-edge} 0)"><g clip-path="url(#{id}-ginger)">{@render peeledGinger()}</g></g>
    {/if}
  </g>
  {#each rootBits as s (s.i)}
    {@const at=Math.floor(s.i/12)+.07+(s.i%12)*.042}
    {@const fall=part(strokes,at,at+.49)}
    {#if fall>0}<g transform="translate({mix(161+5*s.x,157+29*s.x,fall)} {mix(90+48*(s.i%12)/12,150+7*s.y,fall*fall)}) rotate({s.angle-15*fall})">{@render shreds()}</g>{/if}
  {/each}
{/snippet}

{#if step===1}{@render squeeze()}{:else if step===2}{@render fineOnion()}{:else if step===4}{@render slash()}{:else if step===7}{@render grate()}{/if}

<style>
  .red-onion :global(path:nth-child(1)) { fill: #9c547e; stroke: #75415f; }
  .red-onion :global(path:nth-child(2)) { fill: #f0d7e3; stroke: #ab7396; }
  .red-onion :global(path:nth-child(3)) { stroke: #b2789c; }
  .poultry-board :global(path:nth-child(1)) { fill: #91565a; }
  .poultry-board :global(path:nth-child(2)) { fill: #dcaaa4; }
  .poultry-board :global(path:nth-child(3)) { stroke: #c28b86; }
  .poultry-board :global(ellipse) { fill: #ab7773; }
</style>
