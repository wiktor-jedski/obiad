<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, ripples } from './CarbonaraFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { dumpling, dough, portions } from './TiroleanDumplingsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const water='#a1c8cc';
  const cookedScale=.83;
</script>

{#snippet pot(x:number,y:number,scale:number,heat:number,boil:number,pace:number)}
  <g transform="translate({x} {y}) scale({scale}) translate(-160 -112)">
    {@render burner(160,168,heat)}<SoupVessel fill={water}/>
    <path d="M108 113 q5 -6 15 -7 m58 15 q12 -2 17 -5" stroke="#d5e7df" stroke-width="1.7" fill="none"/>
    <g transform="translate(160 112)">{@render ripples(pace,boil)}</g>
    <g transform="translate(165 94)">{@render steam(pace,.82*boil)}</g>
  </g>
{/snippet}

{#snippet inWater(i:number,x:number,y:number,size:number,under:number,cooked:number)}
  {@const line=21-27*under}
  {@const halfWidth=16*Math.sqrt(Math.max(0,1-(line/20)**2))}
  <g transform="translate({x} {y}) scale({size})">
    <clipPath id="{id}-surface{i}"><path d="M-23 -24 H23 V{line} Q9 {line-1.6} 0 {line} T-23 {line}Z"/></clipPath>
    <g clip-path="url(#{id}-surface{i})">{@render dumpling(i,1,cooked)}</g>
    {#if halfWidth>0}<path d="M{-halfWidth} {line} Q{-halfWidth/2} {line+1.5} 0 {line} T{halfWidth} {line}" fill="none" stroke="#d7e9e2" stroke-width="1.5" opacity={Math.min(1,under*3)}/>{/if}
  </g>
{/snippet}

{#snippet shapingBoard(x:number,y:number,scale:number)}
  <g transform="translate({x} {y}) scale({scale}) translate(-160 -119)">{@render board()}</g>
{/snippet}

{#snippet shape()}
  {@const t=4*part(p,.012,.98)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const v=portions[k]}
  {@const dip=part(f,.015,.25)}
  {@const scoop=ease(f,.29,.40)}
  {@const roll=ease(f,.39,.57)}
  {@const smooth=ease(f,.51,.73)}
  {@const carry=ease(f,.74,.875)}
  {@const put=ease(f,.835,.89)}
  {@const drip=part(f,.12,.27)}
  {@const bite=(k+scoop)/4}
  {@const sx=mix(mix(91,164,roll),221+v.px,carry)}
  {@const sy=mix(mix(104,84,roll),133+v.py,carry)-13*Math.sin(carry*Math.PI)}
  <g transform="translate(89 106) scale(.83)">{@render bowl()}
    {#if bite<1}<g transform="translate({-9*bite} {5*bite}) scale({Math.sqrt(1-bite)} {1-.78*bite})">{@render dough(1-.8*bite)}</g>{/if}
  </g>
  <g transform="translate(55 155) scale(.49 .53)">{@render bowl()}<ellipse rx="63" ry="13.3" fill="#abd2db" stroke="#77a7ae"/><path d="M-48 -2 q7 -4 17 -4 m30 13 q14 1 27 -3" stroke="#e8f4e9" fill="none" stroke-width="2.5"/></g>
  {#if dip>0 && dip<1}
    {#each [-9,9] as dx (dx)}<ellipse cx={55+dx} cy="154" rx={3+8*dip} ry={1+2.6*dip} fill="none" stroke="#f1faf3" stroke-width="1.5" opacity={Math.sin(Math.PI*dip)}/>{/each}
  {/if}
  {#if drip>0 && drip<1}
    {#each [-8,6] as dx (dx)}<path transform="translate({55+dx+7*drip} {130+dx*.22+21*drip*drip})" d="M0 -4 Q-4 1 -2 3 Q1 5 2 2Z" fill="#b9e2e8" stroke="#78a6af" stroke-width=".8" opacity={Math.sin(Math.PI*drip)}/>{/each}
  {/if}
  {@render shapingBoard(221,137,.52)}
  {#each portions as v,i (v)}{#if i<k || (i===k && put===1)}
    <g transform="translate({221+v.px} {133+v.py}) scale({v.size})">{@render dumpling(i)}</g>
  {/if}{/each}
  {#if scoop>0 && put<1}
    <g transform="translate({sx+1.6*Math.sin(smooth*Math.PI*4)} {sy-6*v.size*(1-put)}) rotate({smooth*122*(1-carry)}) scale({v.size*Math.sqrt(scoop)})">{@render dumpling(k,smooth)}</g>
  {/if}
{/snippet}

{#snippet lower()}
  {@const t=4*part(p,.025,.805)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const frame=ease(p,.815,.97)}
  {@const cx=mix(211,160,frame)}
  {@const cy=mix(118,111,frame)}
  {@const z=mix(1.07,1.27,frame)}
  {@const v=portions[k]}
  {@const next=portions[Math.min(3,k+1)]}
  {@const dip=ease(f,.02,.15)}
  {@const go=ease(f,.16,.67)}
  {@const letGo=ease(f,.63,.74)}
  {@const back=ease(f,.76,.99)}
  {@const left=67-174*frame}
  {@const sx=mix(mix(left+.77*v.px,cx+z*v.wx,go),left+.77*next.px,back)}
  {@const sy=mix(mix(137+.77*v.py-20*(1-dip),cy+z*v.wy+3,go)-41*Math.sin(go*Math.PI),137+.77*next.py-20,back)}
  {@const boiling=1-.73*ease(p,.12,.26)+.73*ease(p,.80,.97)}
  {@render pot(cx,cy,z,.9,boiling,p)}
  {@render shapingBoard(left,140,.42)}
  {#if p<.83}<g transform="translate({sx} {sy+7}) rotate({-21*letGo*(1-back)}) scale(.78)" opacity={ease(p,0,.03)-ease(p,.801,.83)}>{@render slotted()}</g>{/if}
  {#each portions as q,i (q)}
    {#if i>k || (i===k && f<.15)}
      <g transform="translate({left+.77*q.px} {137+.77*q.py}) scale({.77*q.size})">{@render dumpling(i)}</g>
    {:else if i===k && f<.74}
      {@render inWater(i,sx,sy,mix(.77,cookedScale*z,go)*q.size,letGo*.85,0)}
    {:else}
      {@render inWater(i,cx+z*q.wx,cy+z*(q.wy+2),cookedScale*z*q.size,.85,0)}
      {#if i===k && f<.94}<ellipse cx={cx+z*q.wx} cy={cy+z*(q.wy+4)} rx={6+15*ease(f,.7,.94)} ry={1+3.1*ease(f,.7,.94)} fill="none" stroke="#e9f5e6" stroke-width="1.5" opacity={1-ease(f,.75,.94)}/>{/if}
    {/if}
  {/each}
{/snippet}

{#snippet simmer()}
  {@const gentle=ease(p,.08,.28)}
  {@const heat=mix(.9,.32,gentle)}
  {@const boil=mix(1,.34,gentle)}
  {@const cook=ease(p,.26,.95)}
  {@render pot(160,111,1.27,heat,boil,p*(1-.36*gentle))}
  {#each portions as q,i (q)}
    {@const lift=6*cook}
    {@render inWater(i,160+1.27*q.wx,111+1.27*(q.wy+2-lift)+cook*Math.sin(p*15+i)*.75,cookedScale*1.27*q.size,.85-.52*cook,cook)}
  {/each}
  {#if gentle>0}<g opacity={gentle}>{@render clock(249,56,'8–20′',part(p,.27,.965))}</g>{/if}
{/snippet}

{#snippet drain()}
  {@const frame=ease(p,.015,.15)}
  {@const cx=mix(160,92,frame)}
  {@const cy=mix(111,118,frame)}
  {@const z=mix(1.27,.91,frame)}
  {@const px=mix(401,221,frame)}
  {@const t=4*part(p,.15,.98)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const q=portions[k]}
  {@const next=portions[Math.min(3,k+1)]}
  {@const srcX=cx+z*q.wx}
  {@const srcY=cy+z*(q.wy-4)}
  {@const toX=px+q.px}
  {@const toY=137+q.py}
  {@const down=ease(f,.01,.14)}
  {@const lift=ease(f,.14,.31)}
  {@const carry=ease(f,.49,.79)}
  {@const release=ease(f,.78,.85)}
  {@const back=ease(f,.85,1)}
  {@const sx=mix(mix(srcX,toX,carry),cx+z*next.wx,back)}
  {@const sy=mix(mix(srcY-18*(1-down)-29*lift,toY,carry)-12*Math.sin(carry*Math.PI),cy+z*(next.wy-4)-18,back)}
  {@render pot(cx,cy,z,.32*(1-frame),.34*(1-.6*frame),p*.63)}
  <g transform="translate({px} 138) scale(1.28 1.1)">{@render plate()}</g>
  {#if p>.12 && p<.999}<g opacity={ease(p,.12,.15)-ease(p,.98,.999)} transform="translate({sx} {sy+6}) rotate({-23*release*(1-back)}) scale(.78)">{@render slotted()}</g>{/if}
  {#each portions as v,i (v)}
    {#if i>k || (i===k && f<.14)}
      {@render inWater(i,cx+z*v.wx,cy+z*(v.wy-4),cookedScale*z*v.size,.33,1)}
    {:else if i<k || (i===k && f>=.85)}
      <g transform="translate({px+v.px} {137+v.py}) scale({v.size})">{@render dumpling(i,1,1)}</g>
    {:else}
      {@render inWater(i,sx,sy,mix(cookedScale*z,1,carry)*v.size,.33*(1-lift),1)}
      {#if f>.21 && f<.56}
        {#each [-7,0,6] as dx,j (dx)}
          {@const d=part(f,.218+.069*j,.348+.069*j)}
          {#if d>0 && d<1}<path d="M{sx+dx} {mix(sy+10,srcY+6,d*d)} q-2.5 4 -1.2 4.8 q3.6 1.2 1.2 -4.8Z" fill="#b2d8dc" stroke="#78a6af" stroke-width=".7"/>{/if}
        {/each}
      {/if}
    {/if}
  {/each}
{/snippet}

{#if step===11}
  {@const warm=ease(p,.18,.88)}
  {@render pot(160,111,1.27,.28+.62*ease(p,.06,.33),warm,p)}
  <g opacity={1-ease(p,.34,.50)}>{@render seasoning(part(p,.015,.36),'salt',160,111,40)}</g>
{:else if step===12}{@render shape()}{:else if step===13}{@render lower()}{:else if step===14}{@render simmer()}{:else if step===15}{@render drain()}{/if}
